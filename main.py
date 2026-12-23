import psutil, sys, time, subprocess
from datetime import datetime


def get_system_info():
    memory = psutil.virtual_memory()
    disk_usage = psutil.disk_usage("/")
    return memory, disk_usage


while True:
    try:
        subprocess.run(["clear"], check=False)
        memory, disk_usage = get_system_info()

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
        subprocess.run(["clear"], check=False)
        sys.exit(130)
