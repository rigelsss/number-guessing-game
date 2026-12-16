import random
import sys

print("Bem-vindo ao Number Guessing Game!")
print("Estou pensando em um número entre 1 e 100.")
print("Escolha a dificuldade e tente adivinhar antes que suas chances acabem.")
print()

numero_secreto = random.randint(1, 100)
print(f"[teste] número secreto: {numero_secreto}")
chances = 5
acertou = False
tentativas = 0

while tentativas < chances:
    try:
        palpite = int(input("Seu palpite: "))
    except ValueError:
        print("Por favor, insira um número válido.")
        sys.exit(1)
    
    tentativas += 1
    if palpite < numero_secreto:
        print(f"O número é maior que {palpite}.")
    elif palpite > numero_secreto:
        print(f"O número é menor que {palpite}.")
    else:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        acertou = True
        break


if not acertou:
    print(f"Suas chances acabaram. O número era {numero_secreto}.")