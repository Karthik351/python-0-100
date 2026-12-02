import json
import sys

with open("services.json", "r") as f:
    services = json.load(f)

alerts = 0

for service in services:
    if service["enabled"] == True and service ["replicas"] < 2:
        print(f"ALERT: {service["name"]} is enabled with only {service["replicas"]} replica(s)!")
        alerts += 1
print(f"Total Alerts: {alerts}")
if alerts > 0:
    sys.exit(1)
else:
    sys.exit(0)
      
