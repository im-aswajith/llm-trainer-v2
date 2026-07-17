import os
import json
from config_loader import load_config

config = load_config()

def rename_model_files(model_path, new_name=None, new_creator=None):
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
        with open(config_path, 'w') as f:
            json.dump(cfg, f, indent=2)
        print(f"✓ Added name='{new_name}' and creator='{new_creator}' to config.json")

if __name__ == "__main__":
    model_path = "./modifiyed"
    if os.path.exists(model_path):
        rename_model_files(model_path)
    else:
        print(f"Model path {model_path} not found. Run training first.")