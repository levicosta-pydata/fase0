#   --- S4.03: Crivo de Eratóstenes comparado com o teste de primalidade individual ---
"""
    Ideia: Calcular a quantidade de números primos positivos até 10^6 usando o Crivo de  Eratóstenes e o 
           teste de primalidade individual, calcular o tempo necessário do  programa para resolver os dois 
           métodos e comparar o custo de cada método.
"""
import math
import time
"""
    Parte 1: Crivo de Eratóstenes
    
    Previsão: Gerar uma lista com todos os números primos até o limite informado, eliminando os múltiplos 
              dos números primos encontrados.
    Invariante: A lista `eh_primo` representa corretamente os candidatos a primos. A cada iteração, os 
                múltiplos do primo atual são eliminados, preservando os números primos.
    Terminação: O laço percorre os valores de 2 até a raiz quadrada do limite. Após eliminar os múltiplos 
                necessários, a compreensão de lista retorna os números restantes.
    Corretude: Todo número composto possui algum divisor primo menor ou igual à sua raiz quadrada. Como os 
               múltiplos são eliminados a partir de p², os números restantes maiores ou iguais a 2 são primos.
    Custo: Complexidade temporal O(n log log n) e espacial O(n), sendo n o limite. A lista booleana ocupa 
           espaço proporcional ao limite.
"""
def crivo_eratostenes(limite: int) -> list[int]:
    if limite < 2:
        return []

    eh_primo = [True] * (limite + 1)
    eh_primo[0] = eh_primo[1] = False

    raiz = math.isqrt(limite)
    for p in range(2, raiz + 1):
        if eh_primo[p]:
            inicio = p * p
            qtd_multiplos = ((limite - inicio) // p) + 1
            eh_primo[inicio : limite + 1 : p] = [False] * qtd_multiplos

    return [i for i, primo in enumerate(eh_primo) if primo]
"""
    Parte 2: Teste individual de primalidade

    Previsão: Verificar se um único número é primo, retornando `True` caso seja e `False` caso contrário.
    Invariante: Durante o laço, nenhum divisor ímpar já testado divide o número. Os casos menores que 2, 
                iguais a 2 e pares são tratados antecipadamente.
    Terminação: O laço testa divisores ímpares até a raiz quadrada de n ou termina antecipadamente quando 
                encontra um divisor.
    Corretude: Se nenhum divisor for encontrado até a raiz quadrada, o número é primo. Caso exista algum 
               divisor nesse intervalo, o número é composto.
    Custo: No pior caso, O(√n) em tempo e O(1) em espaço auxiliar. A verificação antecipada de números pares 
           reduz o trabalho pela metade aproximadamente.
"""
def eh_primo_individual(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    raiz = math.isqrt(n)
    for d in range(3, raiz + 1, 2):
        if n % d == 0:
            return False
    return True
"""
    Parte 3: Geração de primos por testes individuais

    Previsão: Gerar uma lista com todos os números primos até o limite, verificando individualmente cada candidato.
    Invariante: A lista contém somente números primos já encontrados no intervalo percorrido.
    Terminação: A compreensão de lista percorre todos os números de 0 até o limite, encerrando após testar cada 
                candidato.
    Corretude: Cada número é incluído somente quando `eh_primo_individual()` retorna `True`, garantindo que a 
               lista contenha exclusivamente primos.
    Custo: Complexidade temporal O(n√n) como limite superior simplificado, pois cada número pode exigir até O(√n) 
           verificações. O espaço é O(π(n)) para armazenar os primos encontrados, além do espaço auxiliar das chamadas.
"""
def primos_por_teste_individual(limite: int) -> list[int]:
    return [n for n in range(limite + 1) if eh_primo_individual(n)]
"""
    Parte 4: Comparação de desempenho, dicionário e validação

    Previsão: cutar os dois métodos, medir seus tempos, criar um dicionário que associa cada primo à sua posição 
              e verificar se as listas geradas são iguais.
    Invariante: Durante a construção do dicionário, cada primo recebe uma posição correspondente à sua ordem na 
                lista, começando em 1.
    Terminação: As medições terminam após cada algoritmo gerar sua lista. Em seguida, o dicionário é construído, 
                a igualdade é verificada e os resultados são impressos.
    Corretude: O `assert` verifica se os métodos produziram listas idênticas. O dicionário permite consultas rápidas 
               de existência e posição, enquanto os resultados impressos apresentam a quantidade de primos e os 
               tempos medidos.
    Custo: A construção do dicionário custa O(π(n)) em média, com espaço O(π(n)). A comparação das listas custa O(π(n)) 
           no pior caso. As consultas ao dicionário possuem custo médio O(1). A medição utiliza `time.perf_counter()` 
           para calcular o tempo decorrido de cada algoritmo.
"""
if __name__ == "__main__":
    limite = 10**6

    t0 = time.perf_counter()
    primos_crivo = crivo_eratostenes(limite)
    tempo_crivo = time.perf_counter() - t0

    t0 = time.perf_counter()
    primos_indiv = primos_por_teste_individual(limite)
    tempo_indiv = time.perf_counter() - t0

    rank_primos = {primo: idx + 1 for idx, primo in enumerate(primos_crivo)}

    assert primos_crivo == primos_indiv
    print(f"Quantidade de primos até {limite}: {len(primos_crivo)}")
    print(f"Crivo de Eratóstenes: {tempo_crivo:.4f}s")
    print(f"Teste individual:     {tempo_indiv:.4f}s")
    print(f"1000003? {'não' if 1000003 not in rank_primos else rank_primos[1000003]}")
    print(f"Posição do 999983:    {rank_primos[999983]}º primo")