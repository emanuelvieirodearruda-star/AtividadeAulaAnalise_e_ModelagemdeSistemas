import psutil

limite = 10  # espaço livre mínimo (%)

for p in psutil.disk_partitions():
    try:
        uso = psutil.disk_usage(p.mountpoint)

        livre_percent = 100 - uso.percent

        if livre_percent < limite:
            print(f"⚠️ Pouco espaço em: {p.mountpoint}")
            print(f"Espaço livre: {livre_percent:.2f}%\n")

    except PermissionError:
        # Ignora partições que não podem ser acessadas
        continue