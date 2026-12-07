# Day 5 - Exercise 4 (Architect's Ask: lists, split, strip, dicts, pathlib)
#
# Ticket:
# "We have a messy deployment status export in `deployments.txt` (extra spaces,
#  blank lines, comma-separated `service, env, status`).
#  Write a script using `pathlib` that reads `deployments.txt`, cleans up each line,
#  groups the services by environment into a dictionary (e.g. `{'prod': [...], 'staging': [...]}`),
#  and prints each environment's services along with any service that is NOT 'healthy'."

from pathlib import Path
import argparse

p = argparse.ArgumentParser()
p.add_argument("--file", default="deployments.txt")
args = p.parse_args()

envs = {}
data = Path(args.file).read_text().splitlines()

for l in data:
    l = l.strip()
    if not l:
        continue
    parts = l.split(",")
    service, env, status = [p.strip() for p in parts]
    if env not in envs:
        envs[env] = []
    envs[env].append(service)

    if status != "healthy":
        print(f"[ALERT] {service} {(env)} is {status}")

print("\nGrouped by env:")
for env, services in envs.items():
    print(f" {env}: {services}")
    
        



