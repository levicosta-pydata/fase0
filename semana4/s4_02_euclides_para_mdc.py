#   --- S4.02: Algoritmo de Euclides para o MDC ---
"""
    Ideia: Obter o Máximo Divisor Comum (MDC) de dois inteiros quaisquer de forma iterativa e recursiva 
           e, após isso, mostrar os resultados.
"""
"""
    Parte 1: Cálculo do MDC pelo método iterativo
    Previsão: Calcular o Máximo Divisor Comum (MDC) entre dois inteiros utilizando o algoritmo de Euclides, 
              por meio de repetições.
    Invariante: Durante o laço, o MDC de a e b permanece igual ao MDC dos valores originais, pois a substituição 
                por (b, a % b) preserva o resultado.
    Terminação: O laço termina quando b == 0, pois o resto das divisões sucessivas diminui até chegar a zero.
    Corretude: Ao atingir b == 0, a contém o MDC dos valores informados. O uso de abs() garante que o resultado 
               seja não negativo.
    Custo: O algoritmo possui complexidade temporal O(log(min(|a|, |b|))), sendo o algoritmo de Euclides eficiente 
           mesmo para números grandes. O espaço auxiliar é O(1).
"""
def mdc_iterativo(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a
"""
    Parte 2: Cálculo do MDC pelo método recursivo
    
    Previsão: Calcular o MDC utilizando o algoritmo de Euclides por meio de chamadas recursivas, em vez de um laço.
    Invariante: Cada chamada preserva o MDC dos valores anteriores, pois MDC(a, b) = MDC(b, a % b).
    Terminação: A recursão termina quando b == 0, condição em que o resultado é retornado diretamente.
    Corretude: O caso-base retorna o MDC correto, enquanto as chamadas recursivas preservam seu valor até alcançar 
               essa condição.
    Custo: A complexidade temporal é O(log(min(|a|, |b|))), assim como na versão iterativa. Entretanto, o espaço é 
           O(log(min(|a|, |b|))) devido à pilha de chamadas recursivas.
"""
def mdc_recursivo(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    if b == 0:
        return a
    return mdc_recursivo(b, a % b)
"""
    Parte 3: Recebimento e validação dos números inteiros
    
    Previsão: Solicitar um número inteiro ao usuário, repetindo a entrada enquanto o valor informado não puder ser 
              convertido para int.
    Invariante: Enquanto a entrada for inválida, o programa continua solicitando um novo valor, sem retornar um 
                resultado incorreto.
    Terminação: A função termina assim que recebe uma entrada convertível para inteiro. Sua conclusão depende do 
                fornecimento de uma entrada válida.
    Corretude: O uso de int() garante que o valor retornado seja inteiro, enquanto except ValueError impede que entradas 
               textuais inválidas interrompam o programa.
    Custo: O custo depende da quantidade de tentativas. Para uma entrada válida, a conversão possui custo proporcional 
           à quantidade de dígitos informados.
"""
def ler_inteiro(mensagem: str) -> int:
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
"""
    Parte 4: Execução principal e validação do par de números
    
    Previsão: Receber dois inteiros, impedir a entrada simultânea de zeros e apresentar os resultados dos métodos 
              iterativo e recursivo.
    Invariante: Enquanto a == 0 e b == 0, o programa solicita novamente os dois valores. Após a validação, o par pode 
                ser utilizado pelos algoritmos.
    Terminação: O laço termina quando pelo menos um dos números é diferente de zero. Em seguida, os dois métodos são 
                executados e seus resultados apresentados.
    Corretude: A validação impede o cálculo do MDC indefinido para (0, 0). Os dois métodos utilizam o mesmo algoritmo 
               matemático, permitindo comparar seus resultados.
    Custo: A validação possui custo constante por tentativa, desconsiderando o tamanho das entradas. Os cálculos apresentam 
           complexidade temporal O(log(min(|a|, |b|))) e a impressão dos resultados depende da quantidade de dígitos.
"""
if __name__ == "__main__":
    while True:
        a = ler_inteiro("Digite o primeiro inteiro: ")
        b = ler_inteiro("Digite o segundo inteiro: ")
        if a == 0 and b == 0:
            print("MDC indefinido para (0, 0). Tente novamente.")
            continue
        break

    print(f"MDC iterativo: {mdc_iterativo(a, b)}")
    print(f"MDC recursivo: {mdc_recursivo(a, b)}")