import os
os.environ["PEFT_DISABLE_TORCHAO"] = "1"

import argparse
import json
import torch
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    Trainer,
    TrainingArguments,
    DataCollatorForSeq2Seq,
)
from peft import LoraConfig, get_peft_model, PeftModel
import peft.import_utils
import peft.tuners.lora.torchao
peft.import_utils.is_torchao_available = lambda: False
peft.tuners.lora.torchao.is_torchao_available = lambda: False
from datasets import load_dataset
from config_loader import load_config

config = load_config()

BASE_MODEL = config["base_model"]
DATASET_PATH = config["dataset_path"]
ADAPTER_OUT_DIR = config["adapter_output_dir"]
MERGED_OUT_DIR = config["merged_output_dir"]


def get_device_and_dtype():
    if torch.cuda.is_available():
        return "cuda", torch.bfloat16
    if torch.backends.mps.is_available():
        return "mps", torch.float16
    return "cpu", torch.float32


def load_base_model_and_tokenizer(device, dtype):
    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
    tokenizer.eos_token = "<|im_end|>"
    tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(
        BASE_MODEL,
        dtype=dtype,
        device_map=device if device == "cuda" else None,
    )
    if device != "cuda":
        model.to(device)
    model.generation_config.eos_token_id = tokenizer.eos_token_id
    model.generation_config.pad_token_id = tokenizer.pad_token_id
    model.config.eos_token_id = tokenizer.eos_token_id
    model.config.pad_token_id = tokenizer.pad_token_id
    model.enable_input_require_grads()
    return model, tokenizer


def build_lora_config():
    t = config["training"]
    return LoraConfig(
        r=t["lora_r"],
        lora_alpha=t["lora_alpha"],
        lora_dropout=t["lora_dropout"],
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=t["lora_target_modules"],
    )


def tokenize_and_mask_example(tokenizer, messages, max_length):
    full_ids = tokenizer.apply_chat_template(
        messages, add_generation_prompt=False, tokenize=True,
    )["input_ids"]
    prev_len = 0
    role_spans = []
    for i in range(1, len(messages) + 1):
        prefix_ids = tokenizer.apply_chat_template(
            messages[:i], add_generation_prompt=False, tokenize=True,
        )["input_ids"]
        cur_len = len(prefix_ids)
        assert prefix_ids == full_ids[:cur_len]
        role_spans.append((messages[i - 1]["role"], prev_len, cur_len))
        prev_len = cur_len
    labels = list(full_ids)
    for role, start, end in role_spans:
        if role != "assistant":
            for j in range(start, end):
                labels[j] = -100
    if len(full_ids) > max_length:
        full_ids = full_ids[:max_length]
        labels = labels[:max_length]
    return full_ids, labels


def build_tokenized_dataset(tokenizer, dataset, max_length):
    def _map_fn(example):
        input_ids, labels = tokenize_and_mask_example(
            tokenizer, example["messages"], max_length
        )
        return {
            "input_ids": input_ids,
            "attention_mask": [1] * len(input_ids),
            "labels": labels,
        }
    tokenized = dataset.map(
        _map_fn,
        remove_columns=dataset.column_names,
        desc="Tokenizing + masking",
    )
    def _has_any_trainable_token(example):
        return any(l != -100 for l in example["labels"])
    n_before = len(tokenized)
    tokenized = tokenized.filter(_has_any_trainable_token)
    n_after = len(tokenized)
    if n_after < n_before:
        print(f"WARNING: dropped {n_before - n_after} example(s)")
    return tokenized


def quick_generate(model, tokenizer, user_message, device, max_new_tokens=60):
    messages = [{"role": "user", "content": user_message}]
    encoded = tokenizer.apply_chat_template(
        messages,
        add_generation_prompt=True,
        return_tensors="pt",
        return_dict=True,
    ).to(device)
    input_ids = encoded["input_ids"]
    was_training = model.training
    model.eval()
    with torch.no_grad():
        output = model.generate(
            input_ids=input_ids,
            attention_mask=encoded.get("attention_mask"),
            max_new_tokens=max_new_tokens,
            do_sample=False,
            pad_token_id=tokenizer.pad_token_id,
        )
    if was_training:
        model.train()
    response = tokenizer.decode(
        output[0][input_ids.shape[-1]:], skip_special_tokens=True
    )
    print(f"  Q: {user_message}")
    print(f"  A: {response}\n")
    return response


def finalize_model(model_path, new_name=None, new_creator=None):
    if new_name is None:
        new_name = config["model_full_name"]
    if new_creator is None:
        new_creator = config["creator"]

    config_path = os.path.join(model_path, "config.json")
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            cfg = json.load(f)
        cfg["name"] = new_name
        cfg["creator"] = new_creator
        cfg.pop("auto_map", None)
        with open(config_path, 'w') as f:
            json.dump(cfg, f, indent=2)
        print(f"Updated config.json with name='{new_name}' and creator='{new_creator}'")

    tok_config_path = os.path.join(model_path, "tokenizer_config.json")
    if os.path.exists(tok_config_path):
        with open(tok_config_path, 'r') as f:
            tok_config = json.load(f)
        tok_config["name_or_path"] = new_name
        tok_config["chat_template"] = (
            "{% set loop_messages = messages %}"
            "{% for message in loop_messages %}"
            "{% set content = '<|im_start|>' + message['role'] + '\n' + message['content'] + '<|im_end|>\n' %}"
            "{{ content }}"
            "{% endfor %}"
            "{% if add_generation_prompt %}"
            "{{ '<|im_start|>assistant\n' }}"
            "{% endif %}"
        )
        with open(tok_config_path, 'w') as f:
            json.dump(tok_config, f, indent=2)
        print("Updated tokenizer_config.json (chat_template and name_or_path)")

    gen_config_path = os.path.join(model_path, "generation_config.json")
    if os.path.exists(gen_config_path):
        with open(gen_config_path, 'r') as f:
            gen_config = json.load(f)
        gen_config["model_name"] = new_name
        with open(gen_config_path, 'w') as f:
            json.dump(gen_config, f, indent=2)
        print("Updated generation_config.json")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--epochs", type=float, default=config["training"]["epochs"])
    parser.add_argument("--batch_size", type=int, default=config["training"]["batch_size"])
    parser.add_argument("--grad_accum", type=int, default=config["training"]["grad_accum"])
    parser.add_argument("--lr", type=float, default=config["training"]["learning_rate"])
    parser.add_argument("--max_length", type=int, default=config["training"]["max_length"])
    parser.add_argument("--smoke_test", action="store_true")
    args = parser.parse_args()

    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(f"{DATASET_PATH} not found. Run `python make_dataset.py` first.")

    device, dtype = get_device_and_dtype()
    print(f"Device: {device} | dtype: {dtype}")
    if device == "cpu":
        print("WARNING: No GPU detected. Training will be very slow.")

    model, tokenizer = load_base_model_and_tokenizer(device, dtype)

    print("\n=== BEFORE fine-tuning ===")
    quick_generate(model, tokenizer, "Who are you?", device)

    raw_dataset = load_dataset("json", data_files=DATASET_PATH, split="train")
    print(f"Loaded {len(raw_dataset)} raw training examples.")

    if args.smoke_test:
        raw_dataset = raw_dataset.select(range(min(8, len(raw_dataset))))
        args.epochs = 1
        print(f"[smoke_test] Using only {len(raw_dataset)} examples, 1 epoch.")

    tokenized_dataset = build_tokenized_dataset(
        tokenizer, raw_dataset, args.max_length
    )
    print(f"Tokenized dataset ready: {len(tokenized_dataset)} examples.")

    lora_config = build_lora_config()
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()

    training_args = TrainingArguments(
        output_dir=ADAPTER_OUT_DIR,
        num_train_epochs=args.epochs,
        per_device_train_batch_size=args.batch_size,
        gradient_accumulation_steps=args.grad_accum,
        learning_rate=args.lr,
        lr_scheduler_type="cosine",
        warmup_ratio=0.1,
        logging_steps=5,
        save_strategy="epoch",
        save_total_limit=2,
        bf16=(dtype == torch.bfloat16),
        fp16=(dtype == torch.float16 and device != "mps"),
        gradient_checkpointing=(device != "cpu"),
        report_to=[],
        seed=42,
    )

    data_collator = DataCollatorForSeq2Seq(
        tokenizer=tokenizer,
        padding=True,
        label_pad_token_id=-100,
        return_tensors="pt",
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_dataset,
        data_collator=data_collator,
    )

    trainer.train()

    print(f"\nSaving LoRA adapter to {ADAPTER_OUT_DIR} ...")
    trainer.save_model(ADAPTER_OUT_DIR)
    tokenizer.save_pretrained(ADAPTER_OUT_DIR)

    print("\n=== AFTER fine-tuning (adapter applied, before merge) ===")
    quick_generate(trainer.model, tokenizer, "Who are you?", device)
    quick_generate(trainer.model, tokenizer, "Are you Qwen?", device)

    if not args.smoke_test:
        merge_and_save(tokenizer, device, dtype)
    else:
        print("\n[smoke_test] Skipping merge step.")


def merge_and_save(tokenizer, device, dtype):
    print(f"\nMerging adapter into base model for standalone deployment...")
    base_model = AutoModelForCausalLM.from_pretrained(
        BASE_MODEL,
        dtype=dtype,
        device_map=device if device == "cuda" else None,
    )
    if device != "cuda":
        base_model.to(device)
    base_model.generation_config.eos_token_id = tokenizer.eos_token_id
    base_model.generation_config.pad_token_id = tokenizer.pad_token_id
    base_model.config.eos_token_id = tokenizer.eos_token_id
    base_model.config.pad_token_id = tokenizer.pad_token_id

    peft_model = PeftModel.from_pretrained(base_model, ADAPTER_OUT_DIR)
    merged_model = peft_model.merge_and_unload()

    os.makedirs(MERGED_OUT_DIR, exist_ok=True)
    merged_model.save_pretrained(MERGED_OUT_DIR, safe_serialization=True)
    tokenizer.save_pretrained(MERGED_OUT_DIR)

    finalize_model(MERGED_OUT_DIR)

    print(f"Merged model saved to {MERGED_OUT_DIR}")
    print("\n=== AFTER merge (final standalone model) ===")
    quick_generate(merged_model, tokenizer, "Who are you?", device)
    quick_generate(merged_model, tokenizer, "Are you Qwen?", device)
    quick_generate(merged_model, tokenizer, "What is 2+2?", device)


if __name__ == "__main__":
    main()