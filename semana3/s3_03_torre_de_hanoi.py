#   S3.03: Torre de Hanoi recursiva ---
"""
    Ideia: Resolver o problema clássico da Torre de Hanói utilizando recursividade, transferindo 
           n discos de uma haste de origem para uma haste de destino, utilizando uma terceira haste 
           auxiliar.
           
           (1) Validação: receber um número inteiro não negativo de discos,
               rejeitando entradas inválidas.
           (2) Resolução recursiva: transferir os n-1 discos superiores para
               a haste auxiliar, mover o maior disco para o destino e,
               posteriormente, transferir os n-1 discos restantes para o destino.
           (3) Execução principal: iniciar a resolução, apresentar cada movimento
               realizado e contabilizar a quantidade total de movimentos.
        
           Regras do problema:
               - Mover apenas um disco por vez.
               - Nunca colocar um disco maior sobre um disco menor.
               - Utilizar a haste auxiliar para realizar a transferência.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 1: Validação de entrada ---

    Previsão: Receber um número inteiro não negativo n, correspondente à quantidade de discos. 
              Entradas negativas ou não inteiras devem ser rejeitadas, permitindo novas tentativas.
    Invariante: Todas as entradas anteriores foram rejeitadas por serem negativas ou não conversíveis 
                em inteiro. O programa permanece aguardando uma entrada válida ou não vazia.
    Terminação: O laço termina quando uma entrada pode ser convertida em inteiro e satisfaz n >= 0. 
                Caso contrário, solicita nova entrada. A terminação depende de o usuário fornecer uma 
                entrada válida.
    Corretude: Inicialmente, nenhuma entrada foi validada. Cada tentativa inválida é rejeitada e não 
               permite a execução da resolução. Quando n é convertido e satisfaz n >= 0, o break permite 
               prosseguir somente com um valor válido para a função hanoi().
    Custo: O(1) por tentativa, considerando operações de custo unitário. Para k tentativas, o custo total 
           é Θ(k), desconsiderando o tamanho dos textos recebidos e o custo interno de conversão de inteiros.
"""
while True:
    try:
        n = int(input("Insira um inteiro não negativo n para o número de discos da Torre de Hanoi: "))
        if (n < 0):
            print("Entrada inválida. n deve ser um inteiro maior que zero.")
            continue
        break
    except ValueError:
        print("Entrada inválida. n deve ser um inteiro maior que zero.")
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 2: Resolução recursiva da Torre de Hanoi ---

    Previsão: Transferir n discos da haste a para a haste b, utilizando a haste c como auxiliar, respeitando 
              as regras da Torre de Hanói. A função retorna a quantidade total de movimentos realizados.
    Invariante: Cada chamada hanoi(n, a, b, c) deve transferir corretamente os n discos da haste a para a 
                haste b, utilizando b como auxiliar, preservando a ordem dos discos e respeitando as regras 
                do problema.
    Terminação: Para n = 0 ou n = 1, a função retorna diretamente. Para n > 1, são realizadas duas chamadas 
                com argumento n-1. Como n diminui em cada nível recursivo, eventualmente alcança um dos casos-base.
    Corretude: Os casos-base são corretos, pois zero discos exigem zero movimentos e um disco exige apenas uma 
               transferência. Para n > 1, primeiro transfere-se n-1 discos para a haste auxiliar, depois o maior 
               disco para o destino e, por fim, os n-1 discos restantes para o destino. Assim, todas as regras 
               são respeitadas e os discos chegam corretamente à haste final.
    Custo: T(n) = 2T(n-1) + Θ(1), resultando em T(n) = Θ(2^n). O número exato de movimentos é M(n) = 2^n - 1.
           Espaço auxiliar: Θ(n), devido à profundidade da recursão.
"""
def hanoi(n: int, a: str, b: str, c: str) -> int:
    if (n == 0):
        return 0
    if (n == 1):
        print(f"Mover disco 1 de {a} para {c}")
        return 1
    
    passos_1 = hanoi(n - 1, a, c, b)
    print(f"Mover disco {n} de {a} para {c}")
    passos_2 = hanoi(n - 1, b, a, c)

    return passos_1 + 1 + passos_2
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 3: Apresentação final ---

    Previsão: Iniciar a transferência dos n discos entre as hastes A e C, utilizando B como auxiliar. Ao final, 
              apresentar a quantidade total de movimentos realizados.
    Invariante: Durante a execução, cada chamada recursiva realiza corretamente sua transferência parcial e retorna 
                a quantidade correspondente de movimentos. A soma dos resultados representa todos os movimentos 
                executados.
    Terminação: A execução principal termina quando a chamada hanoi() conclui todas as transferências recursivas 
                e retorna o total. Em seguida, o resultado é apresentado e o programa encerra.
    Corretude: Como hanoi() realiza corretamente a transferência dos discos e retorna a soma de todos os movimentos, 
               a variável total recebe exatamente 2^n - 1. A impressão final apresenta a quantidade correta.
    Custo: Θ(2^n), dominado pelas chamadas recursivas e pela impressão de todos os movimentos. Espaço auxiliar: 
           Θ(n), devido à pilha de chamadas recursivas.
"""
if __name__ == "__main__":
    total = hanoi(n, "A", "B", "C")
    print(f"Total de movimentos para n={n}: {total}")