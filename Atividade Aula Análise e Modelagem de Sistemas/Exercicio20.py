import psutil, time, os

while True:
    os.system("cls" if os.name == "nt" else "clear")

    mem = psutil.virtual_memory()
    cpu = psutil.cpu_percent()
    disk = psutil.disk_usage('/')

    net1 = psutil.net_io_counters()
    time.sleep(1)
    net2 = psutil.net_io_counters()

    down = (net2.bytes_recv - net1.bytes_recv)/1024
    up = (net2.bytes_sent - net1.bytes_sent)/1024

    print("RAM:", mem.percent, "%")
    print("CPU:", cpu, "%")
    print("Disco livre:", disk.free/1024**3, "GB")
    print(f"Download: {down:.2f} KB/s | Upload: {up:.2f} KB/s")

    time.sleep(2)