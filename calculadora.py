print("Bem-vindo à sua calculadora!")

continuar = "1"

while continuar == "1":

    print("\nEscolha a operação que deseja realizar:")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Divisão")
    print("4 - Multiplicação")

    operacao = input("Digite o número da operação desejada: ")

    if operacao not in ['1', '2', '3', '4']:
        print("Ops, algo deu errado! Operação inválida!")

    else:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if operacao == '1':
            print("Resultado:", num1 + num2)

        elif operacao == '2':
            print("Resultado:", num1 - num2)

        elif operacao == '3':
            if num2 == 0:
                print("Erro: Não é possível realizar uma divisão pelo número zero.")
            else:
                print("Resultado:", num1 / num2)

        elif operacao == '4':
            print("Resultado:", num1 * num2)

    print("\nDeseja realizar outra operação?")
    print("1 - Sim")
    print("2 - Não")
    continuar = input("Digite o número da opção desejada: ")

    if continuar == "1":
        print("\nReiniciando a calculadora...")
    elif continuar == "2":
        print("Obrigado por usar a calculadora!")
    else:
        print("Opção inválida. Encerrando a calculadora.")
        continuar = "2"
