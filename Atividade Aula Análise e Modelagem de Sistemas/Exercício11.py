import psutil
import time

while True:
    mem = psutil.virtual_memory()
    print(f"Total: {mem.total/1024**2:.2f} MB")
    print(f"Usado: {mem.used/1024**2:.2f} MB")
    print(f"Livre: {mem.available/1024**2:.2f} MB ({mem.percent}%)")
    print("-"*30)
    time.sleep(2)