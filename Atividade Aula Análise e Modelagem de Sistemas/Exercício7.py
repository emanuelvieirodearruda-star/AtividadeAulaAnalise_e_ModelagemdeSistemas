n = int(input("Quantos números deseja inserir? "))

numeros = []

for i in range(n):
    valor = float(input(f"Digite o {i+1}º número: "))
    numeros.append(valor)

print("Maior:", max(numeros))
print("Menor:", min(numeros))
print("Média:", sum(numeros)/len(numeros))