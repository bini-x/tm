import sys, time, subprocess
from helpers.display_processes import display_processes
from helpers.display_system_info import display_system_info
from helpers.get_processes import get_processes
from helpers.get_system_info import get_system_info


def main():
    while True:
        try:
            subprocess.run(["clear"], check=False)

            system_info = get_system_info()
            proc = get_processes()
            display_system_info(system_info)
            display_processes(proc)

            time.sleep(1)
        except KeyboardInterrupt:
            sys.exit(130)


if __name__ == "__main__":
    main()
