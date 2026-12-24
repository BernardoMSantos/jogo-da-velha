tabuleiro = [
    [ 1 , 2 , 3 ],
    [ 4 , 5 , 6 ],
    [ 7 , 8 , 9 ],
]
print(tabuleiro)

escolhaX = int(input("Qual casa X quer jogar? "))

while True:
    inicio = 1
    if escolhaX == inicio: 
        tabuleiro[0].remove(inicio)
        tabuleiro[[0][inicio - 1]].append("X")
        break
    else:
        # Repita até achar a posição certa
        inicio += 1
        continue

print(tabuleiro)
