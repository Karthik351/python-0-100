# Day 4 - Exercise 2: JSON Config Parser
# Goal: Read a JSON config file, update values, and save it back.

import json

config_path = "deploy_config.json"

# TODO:
# 1. Open `config_path` and load it into `config` using `json.load(f)`.
# 2. Print the current app name and replicas: e.g. "payments-api (replicas: 2)"
# 3. Update `config["env"] = "production"` and `config["replicas"] = 4`.
# 4. Write the updated `config` to `"deploy_config_prod.json"` using `json.dump(config, f, indent=2)`.

with open(config_path, "r") as f:
    config = json.load(f) 
print(f"{config["app"]} (replicas:{config["replicas"]})")

config["env"] = "staging"
config["replicas"] = 5

with open(config_path, "w") as f:
    test = json.dump(config, f, indent=2)
