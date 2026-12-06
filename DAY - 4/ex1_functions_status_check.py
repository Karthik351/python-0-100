# Day 4 - Exercise 1: Functions & Return Values
# Goal: Write a reusable function to evaluate server CPU/memory usage.

servers = [
    {"name": "web-01", "cpu": 45, "mem": 60},
    {"name": "db-01", "cpu": 92, "mem": 85},
    {"name": "cache-01", "cpu": 75, "mem": 90},
]

# TODO:
# 1. Define a function `check_health(server, cpu_limit=80, mem_limit=80)` that:
#    - Returns `"CRITICAL"` if `server["cpu"] > cpu_limit` or `server["mem"] > mem_limit`.
#    - Otherwise returns `"OK"`.
# 2. Loop through `servers`, call `check_health(s)`, and print:
#    `web-01: OK`
#    `db-01: CRITICAL`
#    `cache-01: CRITICAL`

def check_health(server, cpu_limit=80, mem_limit=80):
    if server["cpu"] > cpu_limit or server["mem"] > mem_limit:
        return "CRITICAL"
    else:
        return "OK"

for s in servers:
    status = check_health(s)
    print(f"{s['name']}: {status}")
