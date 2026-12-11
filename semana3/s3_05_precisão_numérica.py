#   --- S3.05: Precisão numérica com sum(), math.fsum() e Decimal() ---
"""
    Ideia: Demonstrar a perda de precisão em somas de ponto flutuante, comparando sum(),  math.fsum() 
           e Decimal, aplicadas à operação 0,1 + 10.
    OBS.: O desafio original propõe demonstrar o erro acumulado em sum([0.1] * 10). Entretanto, a 
          partir do Python 3.12, sum() passou a utilizar soma compensada para valores float, melhorando 
          sua precisão. Nas versões anteriores, a soma era sequencial, sem compensação. Essa implementação 
          antiga não deve ser confundida com o algoritmo de Kahan. Por isso, este código utiliza valores 
          de magnitudes extremas para evidenciar a perda de parcelas pequenas, inclusive em versões recentes.
"""
# ---------------------------------------------------------------------------------------------------------------------
#    BIBLIOTECAS:
from decimal import Decimal
import math
"""
    Parte 1: Construção de valores e execução de somas

    Previsão: Comparar três métodos de soma utilizando valores de magnitudes extremas, verificando a precisão 
              dos resultados obtidos.
    Invariante: As listas representam a mesma sequência matemática de valores, preservando a ordem dos 
                elementos em suas respectivas somas.
    Terminação: As listas possuem tamanho fixo e as três funções percorrem uma quantidade finita de elementos, 
                garantindo a conclusão.
    Corretude: Cada método realiza a soma dos elementos conforme sua representação numérica, embora possa 
               apresentar diferenças de precisão decorrentes do tipo e do algoritmo utilizado.
    Custo: Θ(n) para a construção das listas e execução das somas, considerando precisão numérica fixa.
           Espaço: Θ(n), devido ao armazenamento das duas listas.
"""
valores = [1e16] + [0.1] * 10 + [-1e16]
valores_dec = [Decimal("1e16")] + [Decimal("0.1")] * 10 + [Decimal("-1e16")]

res_sum = sum(valores)
res_fsum = math.fsum(valores)
res_dec = sum(valores_dec, Decimal("0"))
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 2: Exibição e comparação dos resultados

    Previsão: Exibir os resultados e verificar se cada método alcançou o valor matematicamente esperado: 1.0.
    Invariante: Cada resultado permanece associado ao método responsável por sua obtenção, permitindo uma 
                comparação independente.
    Terminação: São realizadas três exibições com quantidade fixa de operações, portanto a execução termina 
                após apresentar os resultados.
    Corretude: As comparações verificam a igualdade com 1.0, utilizando o tipo numérico correspondente a 
               cada resultado.
    Custo: Θ(1), considerando os resultados de tamanho limitado.
"""
print(f"sum()     : {res_sum} | == 1.0? {res_sum == 1.0}")
print(f"math.fsum(): {res_fsum} | == 1.0? {res_fsum == 1.0}")
print(f"Decimal   : {res_dec} | == 1.0? {res_dec == Decimal('1.0')}")