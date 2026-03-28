import psutil

for p in psutil.disk_partitions():
    uso = psutil.disk_usage(p.mountpoint)

    print(p.mountpoint)
    print("Total:", uso.total/1024**3, "GB")
    print("Usado:", uso.used/1024**3, "GB")
    print("Livre:", uso.free/1024**3, "GB")
    print("Uso:", uso.percent, "%\n")