import psutil


def get_processes():
    processes = []
    for proc in psutil.process_iter(["pid"]):
        processes.append(
            (proc.pid, proc.name(), proc.cpu_percent(), proc.memory_percent())
        )
    processes = sorted(processes, key=lambda process: process[2], reverse=True)
    return processes[:15]
