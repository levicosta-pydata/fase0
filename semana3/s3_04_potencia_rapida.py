#   --- S3.04: Potência por método ingênuo e por exponenciação quadrática ---
"""
    Ideia: Implementar e comparar três estratégias para calcular a potência de uma base real 
           elevada a um expoente inteiro não negativo.

           (1) Potenciação ingênua: realiza exp multiplicações sucessivas da base, acumulando 
               o resultado em uma variável.
           (2) Potenciação rápida recursiva: utiliza a propriedade de potenciação por quadrados, 
               reduzindo o expoente pela metade quando ele é par.
           (3) Potenciação rápida iterativa: aplica a mesma propriedade por meio de um laço, 
               utilizando a representação binária do expoente.
           (4) Execução principal: recebe e valida a base e o expoente, calcula os resultados 
               pelos três métodos e apresenta a comparação.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 1: Potenciação ingênua

    Previsão: Calcular base^exp por meio de multiplicações sucessivas, iniciando com resultado = 1 
              e multiplicando pela base exp vezes. Para exp = 0, o resultado permanece igual a 1.
    Invariante: resultado = base^i, em que i representa a quantidade de multiplicações já realizadas.
                Portanto, resultado contém a potência correspondente às iterações anteriores.
    Terminação: O laço for percorre os valores de 0 até exp-1. A cada iteração, uma multiplicação 
                é realizada. Após exp iterações, todos os fatores foram multiplicados e o laço termina.
    Corretude: Inicialmente, resultado = 1 = base^0. A cada iteração, resultado é multiplicado por base, 
               passando de base^i para base^(i+1), preservando o invariante. Ao final, resultado = base^exp.
    Custo: T(n) = Θ(n), com n = exp, pois são realizadas exatamente n multiplicações. Espaço auxiliar: Θ(1).
"""
def potencia_ingenua(base: float, exp: int) -> float:
    resultado = 1
    for _ in range(exp):
        resultado *= base
    return resultado
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 2: Potenciação rápida recursiva

    Previsão: Calcular base^exp utilizando exponenciação por quadrados, reduzindo o expoente pela 
              metade quando ele é par e diminuindo uma unidade quando é ímpar.
    Invariante: Cada chamada potencia_rapida_rec(base, exp) deve retornar corretamente base^exp. A 
                cada decomposição, a equivalência matemática da potência deve ser preservada:
                base^n = (base^(n/2))^2, se n for par; base^n = base * base^(n-1), se n for ímpar.
    Terminação: Para exp > 0, o expoente diminui quando é ímpar e é dividido por 2 quando é par. 
                Como exp é inteiro não negativo, eventualmente alcança exp = 0, encerrando a recursão.
    Corretude: O caso-base retorna 1, que corresponde a base^0. Para expoentes pares, calcula-se a 
               metade da potência e eleva-se o resultado ao quadrado. Para expoentes ímpares, multiplica-se
               a base pela potência de expoente exp-1. Ambas as transformações preservam a equivalência 
               matemática, garantindo base^exp.
    Custo: T(n) = T(n/2) + Θ(1), considerando a redução do expoente em até duas chamadas consecutivas. 
           Resulta em Θ(log n). Espaço auxiliar: Θ(log n), devido à pilha de recursão.
"""
def potencia_rapida_rec(base: float, exp: int) -> float:
    if (exp == 0):
        return 1
    if (exp % 2 == 0):
        metade = potencia_rapida_rec(base, exp // 2)
        return metade ** 2
    return base * potencia_rapida_rec(base, exp - 1)
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 3: Potenciação rápida iterativa

    Previsão: Calcular base^exp utilizando exponenciação por quadrados, decompondo o expoente em sua 
              representação binária. A cada iteração, verifica-se se o expoente é ímpar para decidir
              se a potência atual deve ser incorporada ao resultado.
    Invariante: resultado * atual^n = base^exp_original. resultado armazena a contribuição dos fatores 
                já processados, atual representa a potência correspondente à posição binária atual e 
                n contém o expoente ainda não processado.
    Terminação: n é um inteiro não negativo que diminui pela divisão inteira por 2 a cada iteração. 
                Quando n chega a 0, o laço termina.
    Corretude: Inicialmente, resultado = 1, atual = base e n = exp, satisfazendo o invariante. Se n for 
               ímpar, atual é incorporado ao resultado. Em seguida, atual é elevado ao quadrado e n é
               dividido por 2. Essas operações preservam a igualdade do invariante. Quando n = 0, resultado 
               corresponde exatamente a base^exp_original.
    Custo: T(n) = Θ(log n), pois o expoente é dividido por 2 em cada iteração. Espaço auxiliar: Θ(1), 
           pois são utilizadas apenas variáveis auxiliares, sem chamadas recursivas.
"""
def potencia_rapida_iter(base: float, exp: int) -> float:
    resultado = 1
    atual = base
    n = exp
    
    while (n > 0):
        if (n % 2 == 1):
            resultado *= atual
        atual *= atual
        n //= 2
    return resultado
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 4: Execução principal:

    Previsão: Receber uma base real e um expoente inteiro não negativo. Executar os três algoritmos e 
              apresentar os resultados obtidos. Entradas inválidas devem ser rejeitadas, permitindo 
              novas tentativas.
    Invariante: Antes de cada nova tentativa de entrada, todas as tentativas anteriores foram rejeitadas 
                ou a entrada válida ainda está sendo aguardada. Após a validação, base e exp permanecem 
                disponíveis para as três funções de potenciação.
    Terminação: Cada laço de validação termina quando recebe uma base conversível para float e um expoente 
                conversível para int e não negativo. A execução principal termina após os três cálculos
                e a apresentação dos resultados.
    Corretude: As entradas válidas satisfazem os requisitos das três funções. Como os algoritmos calculam 
               a mesma expressão matemática, seus resultados devem coincidir, desconsiderando diferenças de
               arredondamento e limitações da representação em ponto flutuante. Os resultados são apresentados 
               após a execução dos três métodos.
    Custo: A validação possui Θ(1) por tentativa, desconsiderando o tamanho da entrada. Os três cálculos 
           apresentam custo Θ(exp), Θ(log exp) e Θ(log exp), respectivamente. Portanto, o custo total é Θ(exp),
           dominado pela potenciação ingênua. Espaço auxiliar máximo: Θ(log exp),
           devido à chamada recursiva da potenciação rápida.
"""
if __name__ == "__main__":
    while True:
        try:
            base = float(input("Digite a base: "))
            break
        except ValueError:
            print("Entrada inválida. Digite um número real para a base.")
    while True:
        try:
            exp = int(input("Digite o expoente (inteiro >= 0): "))
            if exp < 0:
                print("O expoente deve ser maior ou igual a zero.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Digite um número inteiro para o expoente.")

    print("Ingênua:     ", potencia_ingenua(base, exp))
    print("Rápida (rec):", potencia_rapida_rec(base, exp))
    print("Rápida (it): ", potencia_rapida_iter(base, exp))