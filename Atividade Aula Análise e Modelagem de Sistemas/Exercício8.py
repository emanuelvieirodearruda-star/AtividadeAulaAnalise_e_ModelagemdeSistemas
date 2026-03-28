import random

numero_secreto = random.randint(1, 100)
tentativas = 0

while True:
    chute = int(input("Tente adivinhar (1 a 100): "))
    tentativas += 1

    if chute == numero_secreto:
        print(f"Acertou em {tentativas} tentativas!")
        break
    elif chute < numero_secreto:
        print("Maior!")
    else:
        print("Menor!")