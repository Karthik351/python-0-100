# Day 4 - Exercise 3: Error Handling (try / except / else / finally)
# Goal: Safely load a JSON config file without crashing on missing or invalid files.

import json

def load_config(path):
    # TODO:
    # 1. Wrap `with open(path, "r") as f: return json.load(f)` in a `try` block.
    try:
     with open(path, "r") as f:
        return json.load(f)
    except(FileNotFoundError) as e:
        print(f"[ERROR] File not found: {path}: {e}")
        return None
    except(json.JSONDecodeError) as e:
       print(f"ERROR] Invalid JSON in: {path}: {e}")
    # 2. Catch `FileNotFoundError`: print `f"[ERROR] File not found: {path}"` and return `None`.
    # 3. Catch `json.JSONDecodeError`: print `f"[ERROR] Invalid JSON in: {path}"` and return `None`.
    pass

# Test cases:
for file in ["deploy_config.json", "missing.json"]:
    cfg = load_config(file)
    if cfg:
        print(f"[OK] Loaded {cfg['app']}")

