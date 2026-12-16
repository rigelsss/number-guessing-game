import random
import sys

dificuldades = {
    "1": {"nome": "Fácil", "chances": 10},
    "2": {"nome": "Médio", "chances": 5},
    "3": {"nome": "Difícil", "chances": 3}
}


print("Bem-vindo ao Number Guessing Game!")
print("Estou pensando em um número entre 1 e 100.")
print("Escolha a dificuldade e tente adivinhar antes que suas chances acabem.")
print()

for opcao, nivel in dificuldades.items():
    print(f"{opcao} - {nivel['nome']} ({nivel['chances']} chances)")

dificuldade = input("Escolha a dificuldade: ")

if dificuldade in dificuldades:
    nivel_escolhido = dificuldades[dificuldade]
    chances = nivel_escolhido["chances"]
    
    print(f"Você escolheu: {nivel_escolhido['nome']}. Você tem {chances} chances.")
else:
    print("Opção inválida. Encerrando o jogo.")
    sys.exit(1)
    

numero_secreto = random.randint(1, 100)
print(f"[teste] número secreto: {numero_secreto}")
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