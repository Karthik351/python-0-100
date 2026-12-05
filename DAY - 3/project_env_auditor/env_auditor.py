# Day 3 Bonus Project: .env Config Auditor CLI
# Goal: Compare .env against .env.example and fail CI (exit 1) if any keys are missing or empty.

import argparse
import sys

# TODO:
# 1. Set up `argparse` with `--expected` (default=".env.example") and `--actual` (default=".env").
# 2. Write a helper `load_env(path)` that reads a file, skips blank lines and `#` comments,
#    splits each `KEY=VALUE` line on `=` (use `line.split("=", 1)`), and returns a dict.
# 3. Load both files into `expected` and `actual` dicts.
# 4. Loop through `expected`:
#    - If a key is not in `actual`, print `[MISSING] <key>` and mark `has_errors = True`.
#    - Else if `actual[key] == ""`, print `[EMPTY] <key>` and mark `has_errors = True`.
# 5. Loop through `actual` and print `[EXTRA] <key>` for any key not in `expected`.
# 6. If `has_errors` is True, `sys.exit(1)`. Otherwise print `[OK] Config looks good!`.

def load_env(path):
    env = {}
    with open(path,"r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, value = line.split("=", 1)
            env[key] = value
    return env

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected", default=".env.example")
    parser.add_argument("--actual", default=".env")

    args = parser.parse_args()

    expected = load_env(args.expected)
    actual = load_env(args.actual)

    for key in expected:
        has_errors = False
        if key not in actual:
            print(f"[MISSING] {key}")
            has_errors = True
        elif actual[key] == "":
            print(f"[EMPTY] {key}")
            has_errors = True

    for key in actual:
        if key not in expected:
            print(f"[EXTRA] {key}")

    if has_errors == True:
        sys.exit(1)
    else:
        print(f"[CONFIG] looks good!")

if __name__ == '__main__':
    main()
        




