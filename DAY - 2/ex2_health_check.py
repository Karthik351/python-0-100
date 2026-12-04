import os
import sys
import urllib.request

url = os.environ.get("TARGET_URL", "https://httpbin.org/status/200")

try:
    with urllib.request.urlopen(url, timeout=5) as response:
        if response.status == 200:
            print(f"OK: {url} returned 200")
            sys.exit(0)
except Exception as e:
    print(f"FAIL: {url} failed {e}")
    sys.exit(1)