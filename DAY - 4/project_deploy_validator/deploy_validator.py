# Day 4 Real-Life Project: Deployment Manifest Validator CLI
# Combines Days 1-4: argparse, sys, json, try/except, functions, loops, dicts, file I/O.

import argparse
import json
import sys

# TODO:
# 1. Write `load_manifest(path)` using `try/except (FileNotFoundError, json.JSONDecodeError)`.
#    If it fails, print an error and `sys.exit(1)`.
# 2. Write `validate_service(svc)` that checks:
#    - `"port"` is in `svc`
#    - `svc.get("replicas", 0) >= 1`
#    Return a list of error strings (empty list `[]` if valid).
# 3. In `main()`:
#    - Parse `--manifest` (default="services.json") and `--report` (default="validation_report.json").
#    - Load the manifest, loop through each service, and store `{svc["name"]: errors}` in a `report` dict.
#    - Write `report` to `--report` using `json.dump(..., indent=2)`.
#    - Print `[PASS]` or `[FAIL]` for each service, and `sys.exit(1)` if any service had errors.

def load_manifest(path):
    try:
        with open(path, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"[ERROR] Failed to load {path}: {e}")
        sys.exit(1)

def validate_service(svc):
    errors = []
    if "port" not in svc:
        errors.append("missing port")
    if svc.get("replicas", 0) < 1:
        errors.append(r"replicas must be >= 1")
    return errors

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="services.json")
    parser.add_argument("--report", default="validation_report.json")
    args = parser.parse_args()

    manifest = load_manifest(args.manifest)
    report = {}
    has_errors = False
    for svc in manifest:
        errors = validate_service(svc)
        report[svc["name"]] = errors
        if errors:
            print("[FAIL]")
            has_errors = True
        else:
            print("[PASS]")

    with open(args.report, "w") as f:
        f = json.dump(report, f)
        if has_errors == True:
            sys.exit(1)


if __name__ == "__main__":
    main()

