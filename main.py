import psutil, time

while True:
    print(psutil.cpu_freq())
    time.sleep(2)
