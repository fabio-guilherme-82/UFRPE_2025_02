def eh_bissexto(ano):
    """
    Verifica se um ano é bissexto.
    """
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)

# Bloco principal para interagir com o usuário
if __name__ == "__main__":
    try:
        entrada = int(input("Digite um ano para verificar se é bissexto: "))
        if eh_bissexto(entrada):
            print("O ano {entrada} é bissexto.")
        else:
            print("O ano {entrada} não é bissexto.")
    except ValueError:
        print("Entrada inválida. Por favor, digite um número inteiro.")