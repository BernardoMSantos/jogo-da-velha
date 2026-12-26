tabuleiro = [ # ADM: Preciso ajeitar esse tabuleiro 
    [ 1 , 2 , 3 ],
    [ 4 , 5 , 6 ],
    [ 7 , 8 , 9 ],
]
print(tabuleiro)

# Número par = O
# Número ímpar = X

contador = 0
while True: # A vez de cada jogador
    
    if contador % 2 == 0:
        jogador = "O"
    else: 
        jogador = "X"

    escolhaX = int(input(f"Qual casa {jogador} quer jogar? "))
    inicio = 1

    while True: # Encontrar a posição selecionada pelo jogador
        if escolhaX == inicio: 
            if escolhaX == 1 or escolhaX == 2 or escolhaX == 3:
                t0 = tabuleiro[0]

                t0.remove(inicio)
                indice = inicio - 1
                t0.insert(indice, jogador)

            elif escolhaX == 4 or escolhaX == 5 or escolhaX == 6:
                t1 = tabuleiro[1]

                t1.remove(inicio)
                indice = inicio % 4
                t1.insert(indice, jogador)

            elif escolhaX == 7 or escolhaX == 8 or escolhaX == 9:
                t2 = tabuleiro[2]

                t2.remove(inicio)
                indice = inicio - 7
                t2.insert(indice, jogador)
            
            break
        else:
            # Repita até achar a posição certa
            inicio += 1
        
    contador += 1

    print(tabuleiro)
