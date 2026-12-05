#   --- S2.08: Triângulo de Pascal com n linhas (com laços) ---
"""
    Ideia: Desenvolver a sequência do Triângulo de Pascal sem uso de fórmulas fechadas
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    Previsão: Gerar as n primeiras linhas do Triângulo de Pascal, calculando seus 
              coeficientes binomiais iterativamente, sem utilizar fatoriais.
    Invariante: No laço externo, 'i' representa o índice da linha atual. No início de 
                cada linha, 'valor' é inicializado com 1. No laço interno, 'valor' 
                representa o coeficiente binomial C(i,j), sendo atualizado para C(i,j+1)
                após cada iteração.
    Terminação: O laço externo executa exatamente n iterações. Para cada linha i, o laço 
                interno executa i+1 iterações. Ambos possuem intervalos finitos e crescentes.
    Custo: T(n) = Θ(n²). O laço interno executa i+1 operações por linha. O total de elementos 
           gerados é T(n) = 1+2+...+n = n*(n+1)/2.
"""
while True:
    try:
        n = int(input("Insira um número natural: "))
        if (n <= 0):
            print("Entrada inválida. Por favor, tente novamente...")
            continue
        break
    except ValueError:
        print("Entrada inválida. Por favor, tente novamente...")

for i in range(n):
    valor = 1
    for j in range(i+1):
        print(valor, end=" ")
        valor = valor * (i - j) // (j + 1)
    print()
