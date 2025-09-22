# Mapeamento dos operadores
op_aritmeticos = {'s': '+', 'u': '-', 'm': '*', 'd': '/', 'p': '**'}
op_relacionais = {'i': '==', 'd': '!=', 'M': '>', 'm': '<', 'I': '>=', 'e': '<='}


def calculadora():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    tipo_operacao = input("Tipo de operação (a para aritmética, r para relacional): ")

    if tipo_operacao == 'a':
        operador = input("Operador (s-soma, u-subtração, m-multiplicação, d-divisão, p-potência): ")
        if operador in op_aritmeticos:
            op_escolhido = op_aritmeticos[operador]
            # Usando eval() para simplificar a execução da expressão.
            # Cuidado ao usar eval() com entradas não confiáveis!
            resultado = eval(f"{num1} {op_escolhido} {num2}")
            print(f"O resultado da expressão é: {resultado}")
        else:
            print("Operador aritmético inválido.")

    elif tipo_operacao == 'r':
        operador = input("Operador (i-igual, d-diferente, M-maior, m-menor, I-maior/igual, e-menor/igual): ")
        if operador in op_relacionais:
            op_escolhido = op_relacionais[operador]
            resultado = eval(f"{num1} {op_escolhido} {num2}")
            print(f"A expressão é: {resultado}")
        else:
            print("Operador relacional inválido.")

    else:
        print("Opção de operação inválida.")

# Para executar o programa:
# calculadora()