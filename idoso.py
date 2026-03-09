veinha = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]]

rod = 0

def mostrarveinha():
    for linha in veinha:
        for coluna in linha:
            print(f"{coluna}|", end="")
        print()
        print("----")

def verPalmeiras():
    if(veinha[0][0] and veinha[1][0] and veinha [2][0] == "O"):
        return True
    return False

while rod <= 9:
    mostrarveinha()
    linha = int(input("Digite a linha que você quer jogar"))
    coluna = int(input("Digite a coluna qu você quer jogar"))

    if rod % 2 == 1:
    
        veinha[linha][coluna] = "X"

    else:
        
        veinha[linha][coluna] = "O"

    if (verPalmeiras ()):
        mostrarveinha()
        print("Jogo Finalizado")
        break

    rod += 1

else:
    print("Casa Ocupada")