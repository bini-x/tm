def display_processes(processes):
    for process in processes:
        print(
            f"PID: {process[0]}; NAME: {process[1]}; CPU_PERCENT: {process[2]}; MEMORY_PERCENT: {process[3]}"
        )
