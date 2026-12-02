import sys

info_count = 0
warn_count = 0
error_count = 0

with open("app.log", "r") as f:
    for line in f:
        if "INFO" in line:
            info_count += 1
        elif "WARN" in line:
            warn_count += 1
        elif "ERROR" in line:
            error_count += 1
print(f"=== LOG SUMMARY ==="
      f"\nINFO: {info_count}"
      f"\nWARN: {warn_count}"
      f"\nERROR: {error_count}")
if error_count > 0:
    sys.exit(1)
else:
    sys.exit(0)
        
        
        