import os
import sys
import subprocess

disk = os.environ.get("DISK_THRESHOLD", "80")
threshold = int(disk)

result = subprocess.run(
    ["df", "-h", "/"],
    capture_output=True,
    text=True
)
lines = result.stdout.strip().splitlines()
columns = lines[1].split()
usage = int(columns[4].strip("%"))
print(f"Disk Usage: (usage)% (Threshold: {threshold}%)")

if usage >= threshold:
    print(f"ALERT: Disk usage is above threshold!")
    sys.exit(1)
else:
    print(f"STATUS: Disk usage is healthy.")
    sys.exit(0)