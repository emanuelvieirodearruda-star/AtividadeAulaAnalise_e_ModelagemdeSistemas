import psutil

# Dispositivos de entrada/saída incluem: teclado, mouse, monitor, disco etc.
for p in psutil.disk_partitions():
    print("Dispositivo:", p.device)
    print("Montado em:", p.mountpoint)
    print()