def menu():
    while true:
        print("1 - Somar")
        print("2 - Subtrair")
        print("4 - Dividir")
        print("0 - Sair")

         opcao = int(input("Escolha uma opcao: "))

        match opcao:
            case 0:
                break