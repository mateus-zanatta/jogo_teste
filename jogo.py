import random
import time
import os

temp = "🔴🔴🟠🟠🟡🟡🟢🟢🟣🟣🟤🟤⚫⚫⚪⚪"
figuras = list(temp)

jogo = []
apostas = []

def preenche_matriz():
    for i in range(4):
        jogo.append([])
        apostas.append([])
        for _ in range(4):
            num = random.randint(0, len(figuras)-1)
            jogo[i].append(figuras[num])
            apostas[i].append("🤣")
            figuras.pop(num)

preenche_matriz()

def mostra_tab():
    os.system("cls")
    print (" 1 2 3 ")
    for i in range(4):
        print(f"{i+1}", end="")
        for j in range(4):
            print(f" {jogo[i][j]} ", end="")
        print("\n")
    print("Memorize a posição das cores")
    time.sleep(2)

    print("Contagem regressiva: ", end="")
    for i in range(10, 0 , -1):
        print(i, end=" ", flush=True) 
        time.sleep(1)

    os.system("cls")

def mostra_apostas():
    os.system("cls")
    print(" 1 2 3 4 ")
    for i in range(4):
        for j in range(4):
            print(f" {apostas[i][j]} ", end="")
        print("\n")

def faz_aposta(num):
    while True:
        mostra_apostas()
        posicao = input(f"{num}ª coordenada (linha e coluna): ")
        if len(posicao) != 2: 
            print("Informe uma dezena: ")
            time.sleep(2)
            continue
        x = int(posicao[0])
        y = int(posicao[1])
        try:
            if apostas[x][y] =="🤣":
                apostas[x][y] == jogo[x][y]
                break
            else:
                print("Coordenada já apostada... escolha outra")
                time.sleep(2)
        except IndexError:
            print("Coordenada inálida... Repita")
            time.sleep(2)
    return x, y

def verifica_aposta():
    faltam = 0
    for i in range(4):
        for j in range(4):
            if apostas[i][j] == "🤣"
            faltam += 1
    return faltam


while True:
    x1, y1 = faz_aposta(1)
    x2, y2 = faz_aposta(2)
    mostra_apostas()

    if apostas[x1][y1] == apostas[x2][y2]:
        print("Parabens")
        time.sleep(2)
    else:
        print("Errou")
        time.sleep(4)
        apostas[x1][y1] = "🤣"
        apostas[x2][y2] = "🤣"

        continuar = input("Continuar? (S/N): ").upper()
        if continuar == "N":
            break
    break
