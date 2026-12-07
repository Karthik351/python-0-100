# Day 5 - Exercise 2 (Architect's Ask)
#
# Ticket:
# "Security wants a quick script to audit configured ports in our services_ports.json
#  inventory. Write a CLI tool that reads a JSON file (default: services_ports.json),
#  checks each service's port against a list of banned/insecure ports (21, 23, 80),
#  prints '[INSECURE] <service> is using port <port>' for any violations,
#  and exits with a non-zero exit code if any violations are found."


import sys
import argparse
from pathlib import Path
import json

parser = argparse.ArgumentParser()
parser.add_argument("--file", default="services_ports.json")
args = parser.parse_args()

banned_ports = [21, 23, 80]

with open(args.file, "r") as f:
    data = json.load(f)

has_violations = False
for service, port in data.items():
    if port in banned_ports:
        print(f"[INSECURE] {service} is using port {port}")
        has_violations = True

if has_violations:
    sys.exit(1)


