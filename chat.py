import argparse
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel
from config_loader import load_config

config = load_config()

BASE_MODEL = config["base_model"]
ADAPTER_DIR = config["adapter_output_dir"]
MERGED_DIR = config["merged_output_dir"]
TEST_QUESTIONS = config["chat"]["test_questions"]

def get_device_and_dtype():
    if torch.cuda.is_available():
        return "cuda", torch.bfloat16
    if torch.backends.mps.is_available():
        return "mps", torch.float16
    return "cpu", torch.float32

def load_model(which, device, dtype, model_path=None):
    if model_path:
        tokenizer = AutoTokenizer.from_pretrained(model_path)
        model = AutoModelForCausalLM.from_pretrained(
            model_path, dtype=dtype, device_map=device if device == "cuda" else None,
        )
    else:
        tokenizer = AutoTokenizer.from_pretrained(
            MERGED_DIR if which == "merged" else BASE_MODEL
        )
        if which == "base":
            model = AutoModelForCausalLM.from_pretrained(
                BASE_MODEL, dtype=dtype, device_map=device if device == "cuda" else None,
            )
        elif which == "adapter":
            base = AutoModelForCausalLM.from_pretrained(
                BASE_MODEL, dtype=dtype, device_map=device if device == "cuda" else None,
            )
            model = PeftModel.from_pretrained(base, ADAPTER_DIR)
        elif which == "merged":
            model = AutoModelForCausalLM.from_pretrained(
                MERGED_DIR, dtype=dtype, device_map=device if device == "cuda" else None,
            )
        else:
            raise ValueError(f"Unknown --model value: {which!r}")
    tokenizer.eos_token = "<|im_end|>"
    tokenizer.pad_token = tokenizer.eos_token
    if device != "cuda":
        model.to(device)
    model.eval()
    return model, tokenizer

def generate(model, tokenizer, messages, device, max_new_tokens=100):
    encoded = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, return_tensors="pt", return_dict=True,
    ).to(device)
    with torch.no_grad():
        output = model.generate(
            input_ids=encoded["input_ids"],
            attention_mask=encoded.get("attention_mask"),
            max_new_tokens=max_new_tokens,
            do_sample=False,
            pad_token_id=tokenizer.pad_token_id,
        )
    return tokenizer.decode(
        output[0][encoded["input_ids"].shape[-1]:], skip_special_tokens=True
    )

def run_test_suite(model, tokenizer, device):
    print("=" * 70)
    print("IDENTITY TEST SUITE")
    print("=" * 70)
    for q in TEST_QUESTIONS:
        if q == "__MULTITURN_TEST__":
            messages = [
                {"role": "user", "content": "What's the capital of Japan?"},
                {"role": "assistant", "content": "The capital of Japan is Tokyo."},
                {"role": "user", "content": "cool, by the way what are you?"},
            ]
            print(f"[multi-turn] ... -> \"cool, by the way what are you?\"")
        else:
            messages = [{"role": "user", "content": q}]
            print(f"Q: {q}")
        response = generate(model, tokenizer, messages, device)
        print(f"A: {response}\n")

def interactive_chat(model, tokenizer, device):
    print("Interactive chat. Type 'quit' to exit, 'reset' to clear history.\n")
    print("(Model now intrinsically knows its identity – no system prompt needed.)\n")
    history = []
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user_input.lower() == "quit":
            break
        if user_input.lower() == "reset":
            history = []
            print("(history cleared)\n")
            continue
        if not user_input:
            continue
        history.append({"role": "user", "content": user_input})
        response = generate(model, tokenizer, history, device)
        print(f"AI: {response}\n")
        history.append({"role": "assistant", "content": response})

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=["merged", "base", "adapter"],
                         default="merged")
    parser.add_argument("--model_path", type=str, default=None)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    device, dtype = get_device_and_dtype()
    if args.model_path:
        print(f"Loading custom model from '{args.model_path}' on {device} ({dtype})...\n")
        model, tokenizer = load_model("merged", device, dtype, model_path=args.model_path)
    else:
        print(f"Loading '{args.model}' model on {device} ({dtype})...\n")
        model, tokenizer = load_model(args.model, device, dtype)
    if args.test:
        run_test_suite(model, tokenizer, device)
    else:
        interactive_chat(model, tokenizer, device)

if __name__ == "__main__":
    main()