# Day 3 - Exercise 1: Lists & For Loops
# Goal: Loop through a list of services and check their status.

services = ["nginx", "postgres", "redis", "docker", "cron"]
down_services = ["redis", "cron"]

# TODO:
# 1. Loop through `services` using a `for` loop.
# 2. If the service is in `down_services`, print: "[ALERT] <service> is DOWN"
# 3. Otherwise, print: "[OK] <service> is running"

for s in services:
    if s in down_services:
        print(f"[ALERT] {s} is DOWN")
    else:
        print(f"[OK] {s} is running")