# Helper module for Incident Triage CLI
import json
import sys

# TODO:
# 1. `load_json(path)`: open `path`, return `json.load(f)`.
#    Catch `(FileNotFoundError, json.JSONDecodeError)` -> print error and `sys.exit(1)`.
# 2. `classify_alert(alert)`:
#    - If `alert["value"] >= alert["threshold"] * 1.2` -> return `"CRITICAL"`
#    - Else if `alert["value"] >= alert["threshold"]` -> return `"WARNING"`
#    - Else -> return `"INFO"`
# 3. `match_runbook(service, runbooks)`:
#    - Return `runbooks.get(service, "No runbook found - escalate to on-call")`

def load_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except(Exception, json.JSONDecodeError) as e:
        print("error")
        sys.exit(1)

def classify_alert(alert):
    if alert["value"] >= alert["threshold"] * 1.2:
        return "CRITICAL"
    elif alert["value"] >= alert["threshold"]:
        return "WARNING"
    else:
        return "INFO"

def match_runbook(service, runbooks):
    return runbooks.get(service, "No rubnook found - escalate to on-call")
    