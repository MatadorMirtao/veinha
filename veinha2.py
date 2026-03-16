veinha = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

rod = 0


def mostrarveinha():
    print("\n   0   1   2")
    for i in range(3):
        print(i, end="  ")
        for j in range(3):
            print(veinha[i][j], end="")
            if j < 2:
                print(" | ", end="")
        print()
        if i < 2:   
            print("  -----------")


def verificarpalmeiras(flaco):


    for linha in veinha:
        if linha[0] == linha[1] == linha[2] == flaco:
            return True


    for i in range(3):
        if veinha[0][i] == veinha[1][i] == veinha[2][i] == flaco:
            return True


    if veinha[0][0] == veinha[1][1] == veinha[2][2] == flaco:
        return True

    if veinha[0][2] == veinha[1][1] == veinha[2][0] == flaco:
        return True

    return False


print("===== JOGO DA VELHA =====")
print("Jogador 1 = X")
print("Jogador 2 = O")

while rod < 9:

    mostrarveinha()

    if rod % 2 == 0:
        flaco = "X"
    else:
        flaco = "O"

    print(f"\nVez do {flaco}")

    linha = int(input("Digite a linha: "))
    coluna = int(input("Digite a coluna: "))

    if veinha[linha][coluna] != " ":
        print("Essa casa já está ocupada! Tente novamente.")
        continue

    veinha[linha][coluna] = flaco

    if verificarpalmeiras(flaco):
        mostrarveinha()
        print(f"\nJogador {flaco} venceu!")
        break

    rod += 1

else:
    mostrarveinha()
    print("\nDeu velha!")