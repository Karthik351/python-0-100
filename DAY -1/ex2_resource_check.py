import os
import sys

cpu = os.environ.get("CPU_PERCENT", "45")
mem = os.environ.get("MEM_PERCENT", "60")

cpu_usage = int(cpu)
mem_usage = int(mem)

print(f"CPU: {cpu_usage}%")
print(f"MEM: {mem_usage}%")

if cpu >= "90" or mem >= "90":
    print(f"STATUS: CRITICAL - Resource limit exceeded!")
    sys.exit(1)
elif  cpu >= "75" or mem >= "75":
    print(f"STATUS: WARNING - High resource usage.")
    sys.exit(0)
else:
    print(f"STATUS: OK")
    sys.exit(0)