#   S3.01: Fibonacci iterativo e recursivo com temporizador de execução
"""
    Ideia: Desenvolver a sequência de fibonacci por uso de laços e recurssão e, após isso, usar
           da biblioteca "time" para registrar o tempo necessário para finalizar os dois métodos,
           usando n = 35m onde:
               1. Iterativa: atualiza dois termos consecutivos da sequência em um laço,
                  evitando recalcular valores já obtidos.
               2. Recursiva: calcula cada termo pela definição matemática da sequência,
                  chamando a própria função para obter os dois termos anteriores.
           Definição matemática:
               F(0) = 0
               F(1) = 1
               F(n) = F(n-1) + F(n-2), para n >= 2.
"""
# ---------------------------------------------------------------------------------------------------------------------
import time
"""
    --- Parte 1: Fibonacci iterativo ---
    
    Previsão: calcular o termo F(n) da sequência de Fibonacci, mantendo armazenados somente os dois
              termos consecutivos necessários para calcular o próximo termo.
    Invariante: F0 = F(i-2) e F1 = F(i-1), para i >= 2. Ou seja, as variáveis armazenam os dois termos 
                anteriores ao termo que será calculado na iteração atual.
    Terminação: v = n + 1 - i é um inteiro não negativo que diminui em 1 a cada iteração. Quando i = n + 1, 
                o laço termina.
    Custo: T(n) = Θ(n), pois o laço executa n-1 iterações para n >= 2, realizando uma quantidade constante 
           de operações por iteração. Complexidade espacial auxiliar: Θ(1).
"""
def fib_iterativo(n):
    (F0, F1) = (0, 1)
    for _ in range(2, n+1):
        (F0, F1) = (F1, F0+F1)
    return F0
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 2: Fibonacci recursivo ---

    Previsão: calcular o termo F(n) por meio da definição matemática da sequência, decompondo o problema em 
              duas chamadas recursivas: F(n-1) e F(n-2).
    Invariante: para cada chamada fib_recursivo(k), a função deve retornar corretamente o k-ésimo termo da 
                sequência de Fibonacci, considerandoos casos-base F(0) = 0 e F(1) = 1.
    Terminação: o argumento k diminui em cada chamada recursiva, passando para k-1 e k-2. Como k é um inteiro 
                não negativo, as chamadas eventualmente alcançam os casos-base k <= 1.
    Custo: T(n) = T(n-1) + T(n-2) + Θ(1), resultando em T(n) = Θ(φ^n), onde φ = (1 + √5)/2 ≈ 1,618. Complexidade 
           espacial: Θ(n), devido à profundidade máxima da pilha de chamadas recursivas.
"""
def fib_recursivo(n):
    if n <= 1:
        return n
    return fib_recursivo(n - 1) + fib_recursivo(n - 2)
# ---------------------------------------------------------------------------------------------------------------------
n = 35

# Medição do algoritmo iterativo
inicio = time.perf_counter()
resultado_it = fib_iterativo(n)
tempo_it = time.perf_counter() - inicio
# Medição do algoritmo recursivo
inicio = time.perf_counter()
resultado_rec = fib_recursivo(n)
tempo_rec = time.perf_counter() - inicio

print(f"Resultado: {resultado_it}")
print(f"Tempo Iterativo: {tempo_it:.8f} segundos")
print(f"Tempo Recursivo: {tempo_rec:.6f} segundos")

"""
Resultado: 5702887
Tempo Iterativo: 0.00000680 segundos
Tempo Recursivo: 2.211458 segundos
"""