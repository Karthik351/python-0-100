# Day 5 - Exercise 3 (Architect's Ask)
#
# Ticket:
# "We want a lightweight container health check script. It should run a shell
#  command (default: `printf "auth-api Up\nbilling-db Exited\ncache-redis Up\n"`,
#  or any command passed via `--cmd`), capture its output, check each line,
#  and print '[ALERT] <line>' for any container that is NOT 'Up'.
#  If any container is down, exit with code 1."

import argparse
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument(
    "--cmd",
    default=r'printf "auth-api Up\nbilling-db Exited\ncache-redis Up\n"',
)
args = parser.parse_args()

result = subprocess.run(args.cmd, shell=True, capture_output=True, text=True)

has_unhealthy = False

for line in result.stdout.splitlines():
    if not line.strip():
        continue

    parts = line.split()
    status = parts[-1] if parts else ""

    if status != "Up":
        print(f"[ALERT] {line}")
        has_unhealthy = True

if has_unhealthy:
    sys.exit(1)
