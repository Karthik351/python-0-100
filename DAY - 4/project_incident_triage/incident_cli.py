# Day 4 Mega Project: Incident Triage & Runbook Automation CLI
# Combines: os.environ, sys, argparse, json, try/except, custom modules, dicts, lists, loops, file I/O.

import argparse
import json
import os
import sys
from triage_helpers import load_json, classify_alert, match_runbook

# TODO:
# 1. Set up `argparse` with:
#    - `--alerts` (default="alerts.json")
#    - `--runbooks` (default="runbooks.json")
#    - `--output` (default="incident_report.json")
#    - `--strict` (action="store_true", help="Exit 1 if any CRITICAL alerts exist")
# 2. Read `oncall = os.environ.get("ONCALL_TEAM", "platform-sre")`.
# 3. Load `alerts` and `runbooks` using `load_json(...)`.
# 4. Build `summary = {"CRITICAL": 0, "WARNING": 0, "INFO": 0}` and `incidents = []`.
# 5. Loop through `alerts`:
#    - Classify severity with `classify_alert(alert)`.
#    - Increment `summary[severity]`.
#    - If severity is `"CRITICAL"` or `"WARNING"`, look up `action = match_runbook(alert["service"], runbooks)`
#      and append `{"id": alert["id"], "service": alert["service"], "severity": severity, "action": action}` to `incidents`.
# 6. Save `{"oncall_team": oncall, "summary": summary, "incidents": incidents}` to `--output` as JSON.
# 7. Print the summary, and if `args.strict` and `summary["CRITICAL"] > 0`, call `sys.exit(1)`.


parser = argparse.ArgumentParser()
parser.add_argument("--alerts", default="alerts.json")
parser.add_argument("--runbooks", default="runbooks.json")
parser.add_argument("--output", default="incodent_report.json")
parser.add_argument("--strict", action="store_true", help="Exit 1 if any CRITICAL alerts exist")
args = parser.parse_args()

oncall = os.environ.get("ONCALL_TEAM", "platform-sre")

alerts = load_json(args.alerts)
runbooks = load_json(args.runbooks)

summary = {"CRITICAL": 0, "WARNING": 0, "INFO": 0}
incidents = []

for alert in alerts:
    severity = classify_alert(alert)
    summary[severity] += 1
    if severity in ("CRITICAL", "WARNING"):
        action = match_runbook(alert["service"], runbooks)
        incidents.append({"id": alert["id"], "service": alert["service"], "severity": severity, "action": action})
    continue
with open(args.output, "w") as f:
    f = json.dump({"oncall_team": oncall, "summary": summary, "incidents": incidents}, f)

print(summary)
if args.strict and summary["CRITICAL"] > 0:
    sys.exit(1)