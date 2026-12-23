import psutil, sys, time, os
from datetime import datetime


while True:
    try:
        os.system("clear")
        memory = psutil.virtual_memory()
        disk_usage = psutil.disk_usage("/")

        print("---------- tm ----------")
        print(f"CPU Usage: {psutil.cpu_percent()}%")
        print(
            f"[RAM] Total: {memory.total / 1024**3:.1f}GB; Available: {memory.available / 1024**3:.1f}GB; Used: {memory.used / 1024**3:.1f}GB"
        )
        print(
            f"[Disk] Total: {disk_usage.total / 1024**3:.1f}GB; Available: {disk_usage.free / 1024**3:.1f}GB; Used: {disk_usage.used / 1024**3:.1f}GB"
        )
        print(f"Date and Time: {datetime.now().strftime('%d-%m-%Y %H:%M')}")
        time.sleep(1)
    except KeyboardInterrupt:
        print("\nExit")
        sys.exit(130)
