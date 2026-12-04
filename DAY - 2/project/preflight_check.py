import argparse
from pathlib import Path
import subprocess
import urllib.request
import json
import sys

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--disk-threshold", type=int, default=80)
    parser.add_argument("--log-dir", default=".")
    parser.add_argument("--max-log-bytes", type=int, default=100)
    parser.add_argument("--url", default=None)
    parser.add_argument("--json", action="store_true")

    args = parser.parse_args()
    disk_check = subprocess.run(
        ["df", "-h", "/"],
        capture_output=True,
        text=True
    )
    lines = disk_check.stdout.strip().splitlines()
    columns = lines[1].split()
    usage = int(columns[4].strip("%"))
    disk_ok = usage < args.disk_threshold

    large_logs = []
    for file_path in Path(args.log_dir).glob("*.log"):
        size = file_path.stat().st_size
        if size > args.max_log_bytes:
            large_logs.append(file_path.name)
    logs_ok = len(large_logs) == 0

    http_ok = True
    if args.url:
        try:
            with urllib.request.urlopen(args.url, timeout=5) as response:
                http_ok = response.status == 200
        except Exception:
            http_ok = False

    healthy = disk_ok and logs_ok and http_ok
    report = {
    "disk_usage_percent": usage,
    "disk_ok": disk_ok,
    "large_logs": large_logs,
    "logs_ok": logs_ok,
    "http_ok": http_ok,
    "healthy": healthy,
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"=== PRE-FLIGHT CHECK ===")
        print(f"Disk:    {usage}% (OK: {disk_ok})")
        print(f"Logs:    {len(large_logs)} large log(s) (OK: {logs_ok})")
        print(f"HTTP:    {http_ok}")
        print(f"Healthy: {healthy}")

    sys.exit(0 if healthy else 1)

if __name__ == "__main__":
    main()
    



    
    
    
   

