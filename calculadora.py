print ("Bem-vindo à sua calculadora!")
print ("Escolha a operação que deseja realizar:")
print ("1 - Adição")    
print ("2 - Subtração")
print ("3 - Divisão")
print ("4 - Multiplicação")

operacao = input("Digite o número da operação desejada: ")
num1= float(input("Digite o primeiro número: "))
num2= float(input("Digite o segundo número: "))

if operacao == '1':
    print("Resultado:", num1 + num2)

elif operacao == '2':
    print("Resultado:", num1 - num2)

elif operacao == '3':
    print("Resultado:", num1 / num2) 
    if num2 == 0: 
        print ("Erro: Não é possível realizar uma divisão pelo número zero. ")


elif operacao == '4':
    print("Resultado:", num1 * num2)

else:
    print("Ops, algo deu errado! Operação inválida!")

    print ("Deseja realizar outra operação?")
    print ("1 - Sim")
    print ("2 - Não")
    operacao_nova = input ("Digite o número da opção desejada: ")

    if operacao_nova == '1':
         print("Reiniciando a calculadora...")
    else:
         print("Obrigado por usar a calculadora!")