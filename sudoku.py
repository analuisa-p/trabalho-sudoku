def gerarTab(tabuleiro):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j !=0:
                print("|", end=" ")
            valor=tabuleiro[i][j]
            if valor !=0:
                print(valor, end=" ")
            if valor == 0:
                print(".", end=" ")
        print()

def validar(tabuleiro, num, lin, col):
    if num in tabuleiro[lin]:
        return False
    
    for i in range(9):
        if tabuleiro[i][col] == num:
            return False
        
    bloco1= (lin // 3) * 3
    bloco2= (col // 3) * 3
    for i in range(3):
        for j in range(3):
            if tabuleiro[bloco1 + i][bloco2 + j] == num:
                return False
    return True

tabuleiro=[
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9] ]

while True:
    print("""\
        1- Jogar
        2 - Sair""")
    
    escolha= int(input("Insira uma opção: "))

    if escolha == 1:
        print("Para encerrar o jogo digite 'sair' em qualquer campo de entrada")
        while True:
            gerarTab(tabuleiro)
            linha=input("Insira a linha (0-8): ")
            if linha.lower()=="sair":
                print("Saindo...")
                break
            lin=int(linha)
            coluna=input("Insira a coluna (0-8): ")
            if coluna.lower()=="sair":
                print("Saindo...")
                break
            col=int(coluna)
            numero=input("Insira o número (1-9): ")
            if numero.lower()=="sair":
                print("Saindo...")
                break
            num=int(numero)


            if not validar(tabuleiro, num, lin, col):
                print("Movimento Inválido, tente novamente!")
                continue
            tabuleiro[lin][col] = num

    elif escolha == 2:
        print("Saindo...")
        break