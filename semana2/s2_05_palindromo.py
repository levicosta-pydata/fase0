#   --- S2.05: Verificação de palíndromo ---

"""
    Ideia: Inverter um número natural e analisar se ele é palíndromo ou não.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 1: Inversão dos algarismos ---

    Previsão: Construir o inverso de num pela extração sucessiva de seus algarismos.
    Invariante: num contém os algarismos não processados e inv contém, em ordem inversa, 
                os algarismos já extraídos.
    Terminação: num diminui por divisão inteira por 10 até atingir 0.
    Custo: T(n) = Θ(log n), considerando n > 0 e d algarismos.
"""
while True:
    try:
        num = int(input("Insira um número natural: "))
        if (num < 0):
            print("Entrada inválida. Por favor, tente novamente...")
            continue
        break
    except ValueError:
        print("Entrada inválida. Por favor, tente novamente...")

orig = num
inv = 0

while num > 0:
    digito = num % 10
    inv = inv * 10 + digito
    num //= 10
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 2: Identificação do número palíndromo ---

    Previsão: Comparar o número original com seu inverso para identificar se ambos são iguais.
    Invariante: Não há laço; orig preserva o valor original e inv contém seu inverso completo.
    Terminação: A comparação é executada uma única vez, sem repetição.
    Custo: T(n) = Θ(1), pois são realizadas operações em quantidade fixa.
"""
if (orig == inv):
    print(f"O número {orig} é palíndromo!")
else:
    print(f"O número {orig} não é palíndromo!")