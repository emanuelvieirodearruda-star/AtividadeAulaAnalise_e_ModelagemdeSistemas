import psutil, time

old = psutil.net_io_counters()

while True:
    time.sleep(1)
    new = psutil.net_io_counters()

    down = (new.bytes_recv - old.bytes_recv)/1024
    up = (new.bytes_sent - old.bytes_sent)/1024

    print(f"Download: {down:.2f} KB/s | Upload: {up:.2f} KB/s")

    old = new