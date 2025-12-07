# Calculadora simples em Python
# Operações: soma, subtração, multiplicação e divisão

def calcular():
    print("=== Calculadora Simples ===")
    print("Escolha uma operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    opcao = input("Digite a opção (1-4): ")

    if opcao not in ["1", "2", "3", "4"]:
        print("Opção inválida!")
        return

    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))




    if opcao == "1":
        resultado = n1 + n2
        operacao = "Soma"
    elif opcao == "2":
        resultado = n1 - n2
        operacao = "Subtração"
    elif opcao == "3":
        resultado = n1 * n2
        operacao = "Multiplicação"
    else:
        if n2 == 0:
            print("Erro! Não é possível dividir por zero.")
            return
        resultado = n1 / n2
        operacao = "Divisão"

    print(f"\n{operacao} = {resultado}")


calcular()
