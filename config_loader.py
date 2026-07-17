import json
import os

DEFAULT_CONFIG_PATH = "config.json"

def load_config(config_path=None):
    if config_path is None:
        config_path = os.environ.get("SLUPZY_CONFIG", DEFAULT_CONFIG_PATH)
    with open(config_path, "r") as f:
        return json.load(f)