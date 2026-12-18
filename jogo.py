import random

DIFICULDADES = {
    "1": {"nome": "Fácil", "chances": 10},
    "2": {"nome": "Médio", "chances": 5},
    "3": {"nome": "Difícil", "chances": 3}
}


def mostrar_boas_vindas():
    print("Bem-vindo ao Number Guessing Game!")
    print("Estou pensando em um número entre 1 e 100.")
    print("Escolha a dificuldade e tente adivinhar antes que suas chances acabem.")
    print()
    


def escolher_dificuldade(dificuldades: dict) -> int:
    for opcao, nivel in dificuldades.items():
        print(f"{opcao} - {nivel['nome']} ({nivel['chances']} chances)")
    
    while True:
        escolha = input("Escolha a dificuldade (1, 2 ou 3): ")
        if escolha in dificuldades:
            chances = dificuldades[escolha]["chances"]
            print(f"Você escolheu {dificuldades[escolha]['nome']} com {chances} chances.")
            return chances
        else:
            print("Opção inválida. Escolha 1, 2 ou 3.")


def pedir_palpite() -> int:
    while True:
        try:
            palpite = int(input("Seu palpite: "))
        
        except ValueError:
            print("Palpite inválido: digite um número entre 1 e 100.")
            continue
        
        if palpite < 1 or palpite > 100:
            print("Palpite inválido: digite um número entre 1 e 100.")
            continue
        
        break  
              
    return palpite
        
        
def jogar(chances: int):
    acertou = False
    tentativas = 0
    
    numero_secreto = random.randint(1, 100)
    
    while tentativas < chances and not acertou:
        palpite = pedir_palpite()
        tentativas += 1

        if palpite < numero_secreto:
            print(f"O número é maior que {palpite}.")
        elif palpite > numero_secreto:
            print(f"O número é menor que {palpite}.")
        elif palpite == numero_secreto:
            acertou = True
            if tentativas == 1:
                print(f"Parabéns! Você acertou em {tentativas} tentativa.")
            else:
                print(f"Parabéns! Você acertou em {tentativas} tentativas.")
            
    if not acertou:
        print(f"Suas chances acabaram. O número era {numero_secreto}.")


def main():
    mostrar_boas_vindas()
    chances = escolher_dificuldade(DIFICULDADES)
    jogar(chances)
    
    
if __name__ == "__main__":
    main()