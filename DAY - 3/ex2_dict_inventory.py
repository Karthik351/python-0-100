# Day 3 - Exercise 2: Dictionaries
# Goal: Store server metadata in a dictionary, inspect it, and update a status.

servers = {
    "web-01": {"ip": "10.0.1.10", "region": "us-east", "status": "up"},
    "db-01": {"ip": "10.0.1.20", "region": "us-east", "status": "down"},
    "cache-01": {"ip": "10.0.2.15", "region": "us-west", "status": "up"},
}

# TODO:
# 1. Loop through `servers` using `.items()` to get both `name` and `info`.
# 2. Print each server like: "web-01 (10.0.1.10) in us-east -> up"
# 3. Update "db-01" status to "up", then print: "db-01 new status: up"

for name, info in servers.items():
    print(f"{name} {info["ip"]} in {info["region"]} -> {info["status"]}")

servers["db-01"]["status"] = "up"
print(f"{name} new status: up")
