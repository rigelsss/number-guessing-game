# Number Guessing Game

Jogo de adivinhação no terminal, feito em Python. O computador sorteia um número de 1 a 100, e você tenta descobrir qual é, com um número limitado de chances que depende da dificuldade escolhida.

## Funcionalidades

- Mensagem de boas-vindas com as regras do jogo
- Três níveis de dificuldade:

  | Nível | Chances |
  |---|---|
  | Fácil | 10 |
  | Médio | 5 |
  | Difícil | 3 |

- A cada palpite errado, o jogo indica se o número secreto é maior ou menor
- Ao acertar, mostra em quantas tentativas você conseguiu
- Ao esgotar as chances, revela o número secreto
- Entradas inválidas (letras, números fora de 1 a 100, dificuldade inexistente) são recusadas com um aviso, sem encerrar o jogo

## Requisitos

- Python 3.12 ou mais recente
- Nenhuma dependência externa: o jogo usa apenas a biblioteca padrão do Python

## Instalação

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/rigelsss/number-guessing-game
   cd number-guessing-game
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   # Windows (PowerShell)
   py -m venv .venv
   .venv\Scripts\Activate.ps1

   # Linux / macOS
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Instale as dependências (o arquivo está vazio, mas o passo fica como padrão):

   ```bash
   pip install -r requirements.txt
   ```

## Como usar

Execute o jogo:

```bash
# Windows
py jogo.py

# Linux / macOS
python3 jogo.py
```

Exemplo de partida:

```
Bem-vindo ao Number Guessing Game!
Estou pensando em um número entre 1 e 100.
Escolha a dificuldade e tente adivinhar antes que suas chances acabem.

1 - Fácil (10 chances)
2 - Médio (5 chances)
3 - Difícil (3 chances)
Escolha a dificuldade (1, 2 ou 3): 2
Você escolheu Médio com 5 chances.
Seu palpite: 50
O número é menor que 50.
Seu palpite: 25
O número é maior que 25.
Seu palpite: abc
Palpite inválido: digite um número entre 1 e 100.
Seu palpite: 37
Parabéns! Você acertou em 3 tentativas.
```

## Decisões

- **Palpite inválido não gasta chance.** Letras ou números fora de 1 a 100 geram um aviso e o jogo pede outro palpite, sem descontar tentativas. Assim, um erro de digitação não prejudica o jogador.

## Tecnologias

- Python 3.12
- Módulo `random` da biblioteca padrão

## Sobre o projeto

Projeto proposto pelo roadmap.sh: https://roadmap.sh/projects/number-guessing-game
