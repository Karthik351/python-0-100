# Day 5 - Exercise 1 (Architect's Ask)
#
# Ticket:
# "Our app servers are filling up /tmp with old .log files. Write a small CLI script
#  that scans a target directory (default: current directory), finds any .log files
#  larger than a given size in bytes (default: 100 bytes), prints which files would
#  be archived, and writes a JSON summary of {filename: size_in_bytes} to
#  archive_report.json. If --dry-run is passed, just print what would happen
#  without writing the report."


import argparse
import sys
import json
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--dir", default="DAY - 5")
parser.add_argument("--bytes", type=int, default=100)
parser.add_argument("--dry-run", action="store_true")
args = parser.parse_args()

summary = {}

'''def check(path, file):
    if file.bytes() > 100:
        print(f"{file} would be archived")
    with open(file, "w") as e:
        e = json.dump(summary, e)'''

for file in Path(args.dir).glob("*.log"):
    size = file.stat().st_size
    if size > args.bytes:
        print(f"{file} would be archived")
        summary[file.name] = size

if not args.dry_run:
    with open("archive_report.json", "w") as e:
        e = json.dump(summary, e, indent=2)
