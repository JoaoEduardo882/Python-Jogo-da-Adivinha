#Jogo da Adivinhação com Python
import random

numero_minimo = int(input("Qual o numero minimo de intervalo?\n"))
numero_maximo = int(input("Qual o numero maximo de intervalo?\n"))

tentativas = int(input("Quantas tentativas para acertar?\n"))

numero_sorteado = random.randint(numero_minimo, numero_maximo)

while True:
    tentativas = int(input(f"Digite um numero entre {numero_minimo} é {numero_maximo}.\n"))

    if tentativas == numero_sorteado:
        print("Parabéns você acertou o numero")
        break
    else:
        tentativas -= 1
        if tentativas == 0:
            print(f"Você não acertou o numero e não tem mais tentativas. O numero era {numero_sorteado}")
            break
        else:
            print(f"Numero errado. Tente Novamente. Você tem {tentativas} tentativas.")