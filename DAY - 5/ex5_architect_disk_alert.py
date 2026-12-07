import argparse
import subprocess
import sys

p = argparse.ArgumentParser()
p.add_argument("--threshold", type=int, default=80)
p.add_argument("--cmd", default="df -h /")
args = p.parse_args()

result = subprocess.run(args.cmd, shell=True, capture_output=True, text=True)
has_alerts = False

for line in result.stdout.splitlines()[1:]:
    parts = line.split()
    if not parts:
        continue
    pct = int(parts[4].rstrip("%"))

    if pct >= args.threshold:
        print(f"[ALERT] {parts[-1]} is at {pct}%")
        has_alerts = True
if has_alerts:
    sys.exit(1)


