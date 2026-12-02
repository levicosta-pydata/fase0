#   --- S2.03: Primalidade por divisão até n-1, depois até √n ---

"""
    Ideia: Calcular e testar se tal inteiro positivo n é primo:
           (1) por tentativa e erro nas divisões até n-1;
           (2) por tentativa e erro nas divisões até √n.
             (Um número é primo se ele possui apenas 2 divisores, sendo eles 1 e ele mesmo.)
             (não usaremos a mesma variável para os dois métodos, mas não necessariamente
              deverão atribuir valores diferentes ao longo do código.)
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 1: Teste de primalidade pelo 1º método ---
    
    Previsão: Identificar se n_1 possui apenas 2 divisores positivos por divisões até 
              n_1 - 1.
    Invariante: Antes de cada iteração, divisores representa a quantidade de divisores 
                encontrados entre 1 e i-1.
    Terminação: O for executa exatamente n_1 - 1 iterações, percorrendo um intervalo finito
                de 1 até n_1 - 1.
    Custo: T(n) = Θ(n), pois são realizadas n_1 - 1 verificações. A validação de entrada é 
           desconsiderada neste custo, pois depende da quantidade de tentativas do usuário.
"""
divisores = 0

while True:
    try:
        n_1 = int(input("Insira um número inteiro maior que 1: "))
        if (n_1 <= 1):
            print("Entrada inválida. Por favor, tente novamente...")
            continue
        break
    except ValueError:
        print("Entrada inválida. Por favor, tente novamente...")

for i in range(1, n_1 + 1):
    if n_1 % i == 0:
        divisores += 1

if divisores == 1:
    print(f"{n_1} é um número primo!")
else:
    print(f"{n_1} não é um número primo!")
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 2: Teste de primalidade pelo 2º método ---
    
    Previsão: Identificar se n_2 é primo verificando seus possíveis divisores somente até √n_2.
    Invariante: Antes de cada iteração, divisores representa a quantidade de divisores encontrados
                entre 1 e i-1.
    Terminação: O for executa exatamente ⌊√n_2⌋ iterações, percorrendo um intervalo finito de
                1 até ⌊√n_2⌋.
    Custo: T(n) = Θ(√n), pois são realizadas ⌊√n_2⌋ verificações. A validação de entrada é 
           desconsiderada neste custo, pois depende da quantidade de tentativas do usuário.
"""
divisores = 0

while True:
    try:
        n_2 = int(input("Insira um número inteiro maior que 1: "))
        if (n_2 <= 1):
            print("Entrada inválida. Por favor, tente novamente...")
            continue
        break
    except ValueError:
        print("Entrada inválida. Por favor, tente novamente...")

for i in range(1, int(n_2**(1/2)) + 1):
    if n_2 % i == 0:
        divisores += 1

if divisores == 1:
    print(f"{n_2} é um número primo!")
else:
    print(f"{n_2} não é um número primo!")
