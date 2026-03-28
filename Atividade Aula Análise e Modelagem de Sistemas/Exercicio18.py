import psutil
import platform

print("Processador:", platform.processor())
print("Núcleos físicos:", psutil.cpu_count(logical=False))
print("Núcleos lógicos:", psutil.cpu_count())
print("Frequência:", psutil.cpu_freq())
print("Número de série: não disponível na maioria dos sistemas")