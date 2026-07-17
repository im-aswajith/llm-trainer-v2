import os
import json
import shutil
from config_loader import load_config

config = load_config()

def finalize_model(model_path, new_name=None, new_creator=None):
    if new_name is None:
        new_name = config["model_full_name"]
    if new_creator is None:
        new_creator = config["creator"]

    if not os.path.exists(model_path):
        print(f"Model path '{model_path}' not found.")
        return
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
    parent_dir = os.path.dirname(model_path)
    new_folder_name = config["merged_output_dir"].strip("./")  # use folder name from config
    new_path = os.path.join(parent_dir, new_folder_name)
    if model_path != new_path and not os.path.exists(new_path):
        shutil.move(model_path, new_path)
        print(f"Folder renamed to '{new_folder_name}'")
        model_path = new_path
    print("\nModel fully branded and ready for upload.")
    print(f"Location: {model_path}")
    print("\nTo upload to Hugging Face using the hf CLI:")
    print(f"  hf auth login")
    print(f"  hf upload your-username/{new_folder_name} {model_path}")

if __name__ == "__main__":
    finalize_model("./modifiyed")   # adjust if needed