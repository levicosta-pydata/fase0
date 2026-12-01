#   --- S2.01: Soma de 1 a n por laço e por fórmula ---

"""
    Ideia: Calcular a soma dos números naturais de 1 a n por duas maneiras:
    (1) Utilizando o laço 'while', acumulando os valores progressivamente;
    (2) Utilizando a fórmula matemática S = n * (n-1) / 2.
        (Soma dos n termos de uma Progressão Aritmética (PA) de razão 1 e termo inicial 1)   
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 1: Soma de 1 a n por laço (while) ---

    Previsão: Para n >= 0, o programa acumula os valores de 1 até n.
    Invariante: Antes de cada iteração, soma_1 == 1 + 2 + ... + i+1, considerando que i 
                representa o número de valores já processados. Equivalentemente, após k 
                iterações, soma_1 = k*(k+1)/2, para 0 <= k <= n_1.
    Terminação: A variável de controle do for percorre os n_1 valores de 'range(n_1)', de 
                0 até 'n_1 - 1'. Como o conjunto de valores é finito, o laço executa 
                exatamente 'n_1' iterações e termina. Para 'n_1' = 0, não ocorre nenhuma iteração.
    Custo: T(n) = Θ(n). Considerando operações explícitas do corpo e controle do laço, o custo 
           é linear em n_1. A validação de entrada é desconsiderada neste custo, pois depende da 
           quantidade de tentativas do usuário.
"""
soma_1 = 0
n_1 = 0

while True:
    try:
        n_1 = int(input("Insira um valor natural para n: "))
        if (n_1 < 0):
            print("n não é um número natural. Tente novamente.")
            continue
        break
    except ValueError:
        print("n não é um número natural. Tente novamente... ")
        
for i in range(n_1):
    soma_1 += i+1

print(f"A soma dos naturais e 1 a {n_1} é {soma_1}")
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 2: Soma de 1 a n por fórmula matemática ---

    Previsão: Para n >= 0, calcular a soma dos números de 1 a n utilizando a fórmula da 
              soma de uma PA.
    Invariante: Não há laço de repetição nesta etapa. A expressão utiliza diretamente o 
                valor de n_2 para calcular o resultado.
    Terminação: Não há estrutura de repetição no cálculo da fórmula.
    Custo: T(n) = Θ(1), pois são executadas operações aritméticas em quantidade fixa, 
           independentemente de n_2. A validação de entrada é desconsiderada neste custo, 
           pois depende da quantidade de tentativas do usuário.
"""
n_2 = 0

while True:
    try:
        n_2 = int(input("Insira um valor natural para n: "))
        if (n_2 < 0):
            print("n não é um número natural. Tente novamente.")
            continue
        break
    except ValueError:
        print("n não é um número natural. Tente novamente... ")

soma_2 = n_2 * (n_2 + 1) / 2
print(f"A soma dos naturais e 1 a {n_2} é {int(soma_2)}")