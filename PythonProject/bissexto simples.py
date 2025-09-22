def eh_bissexto(ano):
    """
    Verifica se um ano é bissexto.
    """
    # A lógica booleana é a mais eficiente e continua a mesma
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)


# Bloco principal para interagir com o usuário
if __name__ == "__main__":
    try:
        entrada = float(input("Digite um ano para verificar se é bissexto: "))

        # 1. Verifica se a entrada é um número inteiro
        if entrada == int(entrada):
            # Converte a entrada para um inteiro para o cálculo
            ano = int(entrada)

            if eh_bissexto(ano):
                print(f"O ano {ano} é bissexto.")
            else:
                print(f"O ano {ano} não é bissexto.")
        else:
            # Informa ao usuário que a entrada precisa ser um número inteiro
            print("Entrada inválida. O ano precisa ser um número inteiro (sem casas decimais).")

    except ValueError:
        # Lida com o caso em que o usuário não digita um número
        print("Entrada inválida. Por favor, digite um número válido.")