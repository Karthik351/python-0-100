# Day 3 Capstone Project: DevOps Service Health Monitor CLI
# Combines:
# - Day 1: os.environ / sys
# - Day 2: argparse CLI, urllib.request, pathlib
# - Day 3: file I/O, lists, dicts, for & while loops

import argparse
import urllib.request
import urllib.error
from pathlib import Path

# TODO:
# 1. Set up `argparse` with:
#    - `--file` (default="targets.txt", help="Path to targets file")
#    - `--retries` (type=int, default=2, help="Max retries per target")
#    - `--output` (default="health_report.txt", help="Output report file")
# 2. Read all non-empty lines from `--file` into a `targets` list.
# 3. Create a `results = {}` dict to store `{url: "UP" or "DOWN"}`.
# 4. Loop through `targets`:
#    - Use a `while` loop up to `args.retries` attempts to call `urllib.request.urlopen(url, timeout=3)`.
#    - If status == 200, mark `results[url] = "UP"` and `break`.
#    - Catch `urllib.error.URLError` / `Exception` and retry; if all retries fail, mark `results[url] = "DOWN"`.
# 5. Write the summary from `results.items()` to `Path(args.output)` AND print it to the terminal.

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", default="targets.txt", help="Path to targets file")
    parser.add_argument("--retries", type=int, default=2, help="Max retries oer target")
    parser.add_argument("--output", default="health_report.txt", help="Output report file")

    args = parser.parse_args()
    targets = [line.strip() for line in open(args.file) if line.strip()]

    results = {}
    for url in targets:
        attempt = 0
        while attempt < args.retries:
            try:
                with urllib.request.urlopen(url, timeout=3) as response:
                    if response.status == 200:
                        results[url] = "UP"
                    break
            except (urllib.error.URLError, Exception) as e:
                attempt += 1
        else:
            results[url] = "DOWN"

    lines = [f"{url}: {status}" for url, status in results.items()]
    report = "\n".join(lines)

    Path(args.output).write_text(report)
    print(report)

if __name__ == '__main__':
    main()
        
               
                    




                              