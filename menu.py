def menu():
    while true:
        print("1 - Somar")
        print("2 - Subtrair")
        print("4 - Dividir")
        print("0 - Sair")

         opcao = int(input("Escolha uma opcao: "))

        match opcao:
            case 1:
                a = float(input("Digite o primeiro numero: "))
                b = float(input("Digite o segundo numero: "))
                print(somar(a, b))
            case 2:
                a = float(input("Digite o primeiro numero: "))
                b = float(input("Digite o segundo numero: "))
                print(subtrair(a, b))
            case 3:
                a = float(input("Digite o primeiro numero: "))
                b = float(input("Digite o segundo numero: "))
                print(multiplicar(a, b))
            case 4:
                a = float(input("Digite o primeiro numero: "))
                b = float(input("Digite o segundo numero: "))
                print(dividir(a, b))
            case 0:
                break 
menu()