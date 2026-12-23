import psutil


def get_system_info():
    memory = psutil.virtual_memory()
    disk_usage = psutil.disk_usage("/")
    cpu_percentage = psutil.cpu_percent()
    return memory, disk_usage, cpu_percentage
