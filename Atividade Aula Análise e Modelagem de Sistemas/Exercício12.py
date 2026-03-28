import psutil
import time

try:
    limite = float(input("Digite o limite de uso da RAM (%): "))
except:
    print("Valor inválido!")
    exit()

while True:
    mem = psutil.virtual_memory()

    print(f"Uso atual: {mem.percent}%")

    if mem.percent > limite:
        print("⚠️ ALERTA: uso de RAM acima do limite!")

    time.sleep(2)