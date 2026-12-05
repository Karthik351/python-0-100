# Day 3 Mini-Project: Access Log Analyzer
# Goal: Read access.log, count status codes, and list any IPs that hit 500 errors.

log_path = "access.log"
status_counts = {}
error_ips = []

# TODO:
# 1. Open `log_path` and loop through each line.
# 2. Split each line into parts: `parts = line.strip().split()`
#    (Each line has: ip, method, path, status_code)
# 3. Grab `ip = parts[0]` and `status = parts[3]`.
# 4. Update `status_counts` (hint: `status_counts[status] = status_counts.get(status, 0) + 1`).
# 5. If `status == "500"` and `ip` is not already in `error_ips`, append `ip` to `error_ips`.
# 6. Print a summary of `status_counts` and `error_ips`.

with open(log_path, "r") as f:
    for line in f:
        parts = line.strip().split()
        ip = parts[0]
        status = parts[3]
        status_counts[status] = status_counts.get(status, 0) + 1
        if status == "500" and ip not in error_ips:
            error_ips.append(ip)
print(f"{error_ips} {status_counts}")

