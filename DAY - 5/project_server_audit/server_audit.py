import argparse
import subprocess
import sys
import json
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("--disk_threshold", default=80, type=int)
p.add_argument("--cmd", default="df -h /")
p.add_argument("--ports_file", default="../services_ports.json")
p.add_argument("--log_dir", default="../")
p.add_argument("--log_bytes", default=100)
args= p.parse_args()

result = subprocess.run(args.cmd, shell=True, capture_output=True, text=True)
banned_ports = {21, 23, 80}
for line in result.stdout.splitlines()[1:]:
    parts = line.split()
    if not parts:
        continue
    pct = int(parts[4].rstrip("%"))

    if pct >= args.disk_threshold:
        print("CRITICAL")
    else:
        print("OK")

with open(args.ports_file, "r") as e:
    data = json.load(e)

    for service, port in data.items():
        if port in banned_ports:
            print(f"{service} is using banned port - ({port})")


for file in Path(args.log_dir).glob("*.log"):
    size = file.stat().st_size

    if size >= args.log_bytes:
        print(f"{file}: {size}")







    
    
