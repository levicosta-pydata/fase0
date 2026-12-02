#   --- S2.04: Amostrar e contar os divisores positivos de n e verificar se n é quadrado perfeito ---

"""
    Ideia: Análise dos divisores positivos de um número natural dado:
           (1) Amostragem de todos os divisores;
           (2) Contagem da quantidade de divisores;
           (3) Verificação se o número dado é quadrado perfeito.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 1: Amostragem e contagem de divisores ---

    Previsão: Imprimir todos os divisores positivos de n e contabilizá-los.
    Invariante: divisores representa a quantidade de divisores encontrados entre 1 e i-1, antes 
                de cada iteração.
    Terminação: O for executa exatamente n iterações, percorrendo 1 até n.
    Custo: T(n) = Θ(n), pois são realizadas n verificações de divisibilidade. A validação de entrada é 
           desconsiderada neste custo, pois depende da quantidade de tentativas do usuário.
"""
divisores = 0

while True:
    try:
        n = int(input("Insira um número natural: "))
        if (n < 0):
            print("Entrada inválida. Por favor, tente novamente...")
            continue
        break
    except ValueError:
        print("Entrada inválida. Por favor, tente novamente...")

print(f"Divisores de {n}: ")
if (n == 0):
    print("1")
    divisores = 1
else:
    for i in range(1, n+1):
        if (n % i) == 0:
            print(i)
            divisores += 1
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 2: Identificação se o número dado é quadrado perfeito ---

    Previsão: Identificar se n é quadrado perfeito pela quantidade ímpar de divisores positivos.
    Invariante: Não há laço; divisores já contém a quantidade total de divisores encontrados.
    Terminação: A condição é avaliada uma única vez, sem repetição.
    Custo: T(n) = Θ(1), pois são realizadas operações em quantidade fixa.
"""
print(f"O número {n} possui {divisores} divisor(es) positivo(s).")

if divisores % 2 != 0:
    print(f"{n} é um quadrado perfeito.")
else:
    print(f"{n} não é um quadrado perfeito.")
