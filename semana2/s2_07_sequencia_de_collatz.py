#   --- S2.07: Sequência de Collatz e suas características ---
"""
    Ideia: Para um número natural n >= 0 e n < 10**6 tal que, dada a função  f : Z+ -> Z+ em que:
                       
                      {n/2    <=> n é par
              f(n) =  {3n + 1 <=> n é ímpar,
            
           mostrar as respectivas características da Sequência de Collatz:
           (1) Comprimento do ciclo f(n);
           (2) n < 10^6 com a maior sequência.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    Previsão: Encontrar o número natural n < 10^6 que produz a sequência de Collatz  de maior 
              comprimento, além de determinar o comprimento da sequência do número informado
              originalmente.
    Invariante: No laço externo, 'n' representa o próximo número a ser analisado, enquanto 
                'melhor_n' e 'maior_tamanho' armazenam o número com maior sequência e seu 
                comprimento entre os números já processados. No laço interno, 'atual' representa 
                o termo corrente da sequência de Collatz e 'tamanho' contabiliza os termos já 
                produzidos, incluindo o termo inicial.
    Terminação: O laço externo termina quando 'n' alcança 10^6, incrementando uma unidade por iteração.
                O laço interno termina quando 'atual' alcança 1. Entretanto, a terminação para todo 
                inteiro positivo depende da conjectura de Collatz, ainda não demonstrada matematicamente 
                em geral.
    Custo: Seja L(k) o comprimento da sequência de Collatz de k. Para N números analisados, o custo 
           total é:
                    T(N) = Θ(N + Σ L(k))
           Portanto, o custo depende da soma dos comprimentos das sequências calculadas, não sendo 
           possível atribuir diretamente uma complexidade Θ(N) ou Θ(N log N).
"""
while True:
    try:
        n = int(input("Insira um número natural: "))
        if (n <= 0) or (n >= 10**6):
            print("Entrada inválida. Por favor, tente novamente...")
            continue
        break
    except ValueError:
        print("Entrada inválida. Por favor, tente novamente...")

orig = n
limite = 10**6
melhor_n = 1
maior_tamanho = 1
tamanho_orig = 1

while (n < limite):
    if n % 100000 == 0:
        print("Calculando... já cheguei em:", n)
    atual = n
    tamanho = 1
    while (atual != 1):
        if (atual % 2 == 0):
            atual //= 2
        else:
            atual = 3 * atual + 1
        tamanho += 1
    if (tamanho > maior_tamanho):
        maior_tamanho = tamanho
        melhor_n = n
    if (n == orig):
        tamanho_orig = tamanho
    n += 1

print(f"\nNúmero n < 10^6 com maior tamanho é {melhor_n}, com o comprimento de {maior_tamanho}")
print(f"Comprimento da sequência para n = {orig} é {tamanho_orig}")
