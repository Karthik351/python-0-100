# Day 3 - Exercise 3: File Reading & Log Parsing
# Goal: Read a log file, count INFO/WARN/ERROR lines, and print a summary.

log_path = "app.log"
counts = {"INFO": 0, "WARN": 0, "ERROR": 0}

# TODO:
# 1. Open `log_path` using `with open(log_path, "r") as f:`
# 2. Loop through each line in `f`.
# 3. Check if "INFO", "WARN", or "ERROR" is in the line, and increment `counts` accordingly.
# 4. Print the final `counts` summary, e.g.:
#    INFO: 3
#    WARN: 2
#    ERROR: 3

with open(log_path, "r") as f:
    for s in f:
        for level in counts:
            if level in s:
                counts[level] += 1

for level, count in counts.items():
    print(f"{level}: {count}")
