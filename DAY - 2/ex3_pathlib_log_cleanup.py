import os
import sys
import pathlib
from pathlib import Path

log = os.environ.get("LOG_DIR", ".")
bytes = os.environ.get("MAX_BYTES", "100")

large_count = 0
for file_path in Path(log).glob("*.log"):
    size = file_path.stat().st_size
    if size > int(bytes):
        print(f"LARGE LOG: {file_path.name} ({size} bytes)")
        large_count += 1
print (f"Total large logs: {large_count}")
if large_count > 0:
    sys.exit(1)
else:
    sys.exit(0)
