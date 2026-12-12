#   --- S3.07: Geração e contagem de combinações de n pares de parênteses ---
"""
    Ideia: Gerar todas as combinações válidas de n pares de parênteses, utilizando recursão, e comparar 
           a quantidade encontrada com o número de Catalan correspondente.
"""
# ---------------------------------------------------------------------------------------------------------------------
import math
"""
   Parte 1: Cálculo da quantidade esperada - Número de Catalan

   Previsão: Calcular a quantidade de combinações válidas de n pares de parênteses utilizando a fórmula 
             dos números de Catalan.
   Invariante: A expressão matemática representa diretamente C_n, sem necessidade de construir as combinações 
               individualmente.
   Terminação: A função executa uma única expressão matemática, portanto termina após calcular o coeficiente 
               binomial.
   Corretude: A fórmula C_n = (2n)! / (n! * (n+1)!) equivale a comb(2n, n) // (n+1), fornecendo a quantidade 
              exata de combinações válidas.
   Custo: Depende do custo de math.comb() e do tamanho dos inteiros envolvidos. Não deve ser considerado Θ(1)
          em uma análise de complexidade de bits.
"""
def catalan(n: int) -> int:
    return math.comb(2*n, n) // (n + 1)
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 2: Geração de combinações válidas por recursão

    Previsão: Gerar e imprimir todas as combinações possíveis de n pares de parênteses, respeitando as regras
              de balanceamento, sem contabilizar explicitamente a quantidade de combinações.
    Invariante: Durante cada chamada recursiva, abertos representa a quantidade de parênteses abertos adicionados 
                e fechados representa a quantidade de parênteses fechados adicionados. Sempre se  mantém 
                0 <= fechados <= abertos <= n, garantindo que nenhuma sequência parcial possua mais fechamentos 
                do que aberturas ou ultrapasse a quantidade permitida de pares.
    Terminação: Cada chamada recursiva adiciona exatamente um parêntese à string atual, aumentando seu
                comprimento em uma unidade. Como a quantidade máxima é 2n caracteres, a recursão termina quando 
                len(atual) == 2*n.
    Corretude: A função gera somente sequências válidas, pois permite adicionar "(" enquanto abertos < n e permite 
               adicionar ")" somente quando fechados < abertos. Assim, nunca existem mais fechamentos  do que 
               aberturas. Quando o comprimento alcança 2n, existem exatamente n aberturas  e n fechamentos, formando 
               uma combinação válida. Como ambas as possibilidadessão exploradas  sempre que permitidas, todas as 
               combinações válidas são geradas uma única vez.
    Custo: Existem C_n combinações válidas, cada uma com 2n caracteres. Portanto, somente a impressão exige Θ(n*C_n) 
           operações de saída. Considerando também a construção das strings por concatenação, o custo de tempo pode 
           chegar a Θ(n²*C_n). O espaço auxiliar é O(n²), considerando as strings mantidas nas chamadas recursivas 
           simultaneamente, além da pilha de recursão O(n).
"""
def gerar_parenteses(n: int, atual: str="", abertos: int=0, fechados: int=0) -> None:
    if len(atual) == 2*n:
        print(atual)
        return
    
    if abertos < n:
        gerar_parenteses(n, atual + "(", abertos + 1, fechados)
    if fechados < abertos:
        gerar_parenteses(n, atual + ")", abertos, fechados + 1)
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 3: Geração e contagem simultânea de combinações

    Previsão: Gerar todas as combinações válidas de n pares de parênteses, imprimindo cada uma e retornando a 
              quantidade total de combinações encontradas.
    Invariante: Durante cada chamada recursiva, abertos e fechados representam as quantidades de parênteses 
                adicionados, mantendo 0 <= fechados <= abertos <= n. A variável total acumula a quantidade de 
                combinações válidas encontradas nos caminhos recursivos já explorados.
    Terminação: Cada chamada recursiva adiciona um caractere à string atual. Como existem no máximo 2n caracteres, 
                a recursão alcança a condição abertos == n and fechados == n, retornando 1. Após explorar todos 
                os caminhos possíveis, as chamadas anteriores retornam a soma das quantidades encontradas.
    Corretude: Toda sequência contabilizada possui exatamente n aberturas e n fechamentos, respeitando a ordem 
               necessária para formar parênteses balanceados. Cada combinação válida é alcançada por um único 
               caminho recursivo e retorna 1 ao ser encontrada. A soma dos retornos contabiliza todas as combinações, 
               sem repetições ou omissões.
    Custo: Existem C_n combinações válidas, cada uma com 2n caracteres. A impressão exige Θ(n*C_n) operações de saída. 
           Considerando as concatenações de strings, o tempo pode chegar a Θ(n²*C_n). O espaço auxiliar é O(n²), 
           considerando as strings mantidas nas chamadas recursivas simultaneamente, além da pilha de recursão O(n). 
           O acumulador total utiliza inteiros de tamanho crescente, pois armazena C_n.
"""
def contar_e_gerar(n: int) -> int:
    def rec(atual: str, abertos: int, fechados: int) -> int:
        if abertos == n and fechados == n:
            print(atual)
            return 1

        total = 0
        if abertos < n:
            total += rec(atual + "(", abertos + 1, fechados)
        if fechados < abertos:
            total += rec(atual + ")", abertos, fechados + 1)
        return total
    return rec("", 0, 0)
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 4: Validação de entrada, execução e verificação de corretude

    Previsão: Receber um número natural n, calcular a quantidade esperada de combinações pela fórmula de Catalan, 
              gerar e contabilizar as combinações válidas e comparar os resultados.
    Invariante: Enquanto a entrada for inválida, o programa solicita um novo valor. Após a validação, n permanece 
                não negativo, esperado armazena C_n e gerado representa a quantidade de combinações efetivamente 
                produzidas.
    Terminação: O laço termina quando recebe uma entrada válida, calcula os resultados e a verificação assert é 
                satisfeita. Entradas negativas ou não conversíveis para int provocam uma nova tentativa. A execução, 
                entretanto, depende de n ser suficientemente pequeno para que a recursão consiga terminar sem exceder 
                o limite de profundidade do Python.
    Corretude: A função catalan(n) fornece a quantidade matemática esperada de combinações. A função contar_e_gerar(n) 
               produz e contabiliza as combinações válidas. A instrução assert verifica se ambas as quantidades 
               coincidem, confirmando a consistência entre o resultado matemático e a geração recursiva.
    Custo: O custo é dominado pela geração e impressão das C_n combinações, com Θ(n²*C_n) como limite para o tempo 
           considerando as concatenações de strings. O cálculo de Catalan também possui custo dependente da aritmética 
           de inteiros grandes. O espaço auxiliar é O(n²), além dos inteiros utilizados nos cálculos. A profundidade 
           máxima da recursão é 2n.
"""
if __name__ == "__main__":
    while True:
        try:
            n = int(input("Insira um número natural n: "))
            if n < 0:
                print("Entrada inválida. Por favor, tente novamente...")
                continue
            esperado = catalan(n)
            gerado = contar_e_gerar(n)
            assert gerado == esperado, f"Divergência: {gerado} != {esperado}"
            print(f"Total para n={n}: {gerado} (C_{n} = {esperado})")
            break
        except ValueError:
            print("Entrada inválida. Por favor, tente novamente...")