#   --- S3.08: Todas as partições de um natural n em somas ---
"""
    Ideia: Calcular a quantidade total de partições, sem repetição, de um número natural qualquer em 
           somas (n = x1 + x2 + ... + xk), onde cada parcela x1 >= x2 >= ... >= xk >= 1 e imprimir
           todas as partições possíveis.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 1: Geração recursiva das partições de um inteiro

    Invariante: Durante cada chamada recursiva, restante representa o valor ainda não particionado,
                enquanto max_parcela estabelece o limite superior da próxima parcela. As parcelas
                escolhidas permanecem em ordem não crescente, garantindo que a soma das parcelas
                já selecionadas com restante seja igual ao inteiro original n.
    Terminação: A cada chamada recursiva, uma parcela positiva é subtraída de restante. Como
                1 <= parcela <= restante, o valor restante diminui estritamente até alcançar zero,
                quando a partição é impressa e a função retorna 1. Como o número de parcelas é limitado
                pelo valor inicial de n, todas as chamadas terminam.
    Corretude: O laço percorre todas as parcelas positivas permitidas, começando pela maior possível.
               A restrição parcela <= max_parcela mantém a ordem não crescente e impede a geração
               de permutações repetidas da mesma partição. Como todas as parcelas possíveis são exploradas,
               nenhuma partição válida é omitida. Quando restante == 0, a soma construída corresponde
               exatamente ao inteiro original, sendo contabilizada uma única vez.
    Custo: Seja p(n) a quantidade de partições de n. Existem p(n) partições impressas, cada uma contendo
           no máximo n parcelas. Considerando a construção das strings e a impressão, o tempo total
           é O(n² * p(n)). O espaço auxiliar é O(n²), considerando as strings mantidas nas chamadas
           recursivas simultaneamente, além da pilha de recursão O(n).
"""
def gerar_particoes(restante: int, max_parcela: int, expressao: str="") -> int:
    if restante == 0:
        print(expressao)
        return 1

    total_particoes = 0
    limite = restante if restante < max_parcela else max_parcela

    for parcela in range(limite, 0, -1):
        if expressao == "":
            nova_expressao = f"{parcela}"
        else:
            nova_expressao = f"{expressao} + {parcela}"

        total_particoes += gerar_particoes(
            restante - parcela, parcela, nova_expressao
        )
    return total_particoes
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 2: Integração e apresentação das partições

    Previsão: Executar a geração de todas as partições de um inteiro n, apresentar as expressões encontradas
              e exibir a quantidade total de partições.
    Invariante: O parâmetro n permanece constante durante a execução. A variável quantidade recebe o número
                de partições retornado pela função gerar_particoes(), correspondente à soma das parcelas
                possíveis do inteiro original.
    Terminação: A função executa uma sequência finita de instruções: imprime o cabeçalho, realiza a chamada
                recursiva responsável pela geração das partições e apresenta o resultado retornado.
    Corretude: Como gerar_particoes(n, n) inicia a decomposição permitindo qualquer parcela positiva até n,
               todas as partições válidas são exploradas. O retorno corresponde à quantidade total encontrada,
               permitindo apresentar corretamente p(n).
    Custo: O custo é dominado pela chamada de gerar_particoes(), com tempo O(n² * p(n)), considerando
           a construção das strings e a impressão das partições. O espaço auxiliar é O(n²), devido às
           strings mantidas na recursão.
"""
def resolver_particoes(n: int) -> None:
    print(f"Partições do inteiro {n}:\n")
    quantidade = gerar_particoes(n, n)
    print(f"\nTotal de partições p({n}) = {quantidade}")

if __name__ == "__main__":
    while True:
        try:
            n = int(input("Digite um número inteiro positivo n: "))
            if n > 0:
                break
            print("O número deve ser maior que zero.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

    resolver_particoes(n)