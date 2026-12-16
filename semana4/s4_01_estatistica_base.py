#   --- S4.01: Maior, menor, media e mediana de uma lista ---
"""
    Ideia: Mostrar os elementos máximo e mínimo de uma lista de número reais e calcular a média e a 
           mediana dos mesmos, sem uso de max, min e statistics.
"""
"""
    Parte 1: Ordenação de uma cópia da lista
    
    Previsão: Criar uma cópia da lista recebida e ordená-la em ordem crescente utilizando Insertion Sort,
              preservando os dados originais.
    Invariante: No início de cada iteração externa, o trecho ordenada[0:i] permanece em ordem crescente.
                Durante o laço interno, os elementos maiores que chave são deslocados para a direita,
                preservando a organização do trecho já processado.
    Terminação: O laço externo percorre os elementos da lista a partir da segunda posição. O laço interno
                decrementa j até encontrar a posição adequada para chave ou alcançar j < 0, garantindo
                a terminação de ambos os laços.
    Corretude: Cada novo elemento é inserido em sua posição correta dentro do trecho anteriormente ordenado.
               Ao final, todos os elementos estão em ordem crescente, sem modificar a lista original.
    Custo: O melhor caso apresenta Θ(n), quando a lista já está ordenada. O caso médio e o pior caso
           apresentam Θ(n²). O espaço auxiliar é O(n), devido à cópia da lista.
"""
def ordenar_copia(valores):
    ordenada = valores.copy()
    for i in range(1, len(ordenada)):
        chave = ordenada[i]
        j = i - 1
        while j >= 0 and ordenada[j] > chave:
            ordenada[j+1] = ordenada[j]
            j -= 1
        ordenada[j+1] = chave
    return ordenada
"""
    Parte 2: Cálculo do resumo estatístico

    Previsão: Calcular o maior, menor, média e mediana dos elementos recebidos, retornando os resultados
              em um dicionário.
    Invariante: Durante o percurso, menor e maior armazenam os extremos encontrados, enquanto soma acumula
                os valores já percorridos. Ao final, representam corretamente toda a lista.
    Terminação: O laço percorre todos os elementos uma única vez. Em seguida, calcula a média e utiliza
                a ordenação para determinar a mediana, finalizando após as operações.
    Corretude: Os extremos são atualizados conforme as comparações, e a soma acumula todos os elementos.
               A média utiliza a soma dividida pela quantidade, enquanto a mediana utiliza o elemento
               central ou a média dos dois centrais, conforme a paridade da lista.
    Custo: O percurso para maior, menor e média possui Θ(n). A ordenação apresenta Θ(n) no melhor caso
           e Θ(n²) no caso médio e pior caso. Portanto, o custo total é Θ(n²) no caso médio e pior caso.
           O espaço auxiliar é O(n).
"""
def resumo_estatistico(valores):
    menor = valores[0]
    maior = valores[0]
    soma = 0.0

    for x in valores:
        if x < menor:
            menor = x
        if x > maior:
            maior = x
        soma += x

    n = len(valores)
    media = soma / n

    ordenada = ordenar_copia(valores)
    meio = n // 2
    if n % 2 == 1:
        mediana = float(ordenada[meio])
    else:
        mediana = (ordenada[meio - 1] + ordenada[meio]) / 2.0

    return {
        "maior": maior,
        "menor": menor,
        "media": media,
        "mediana": mediana,
    }
"""
    Parte 3: Recebimento e armazenamento dos valores

    Previsão: Solicitar n valores numéricos, convertê-los para float e armazená-los em uma lista, repetindo 
              a solicitação caso ocorra uma entrada inválida.
    Invariante: No início de cada iteração externa, dados contém exatamente os valores válidos já recebidos. 
                O laço interno mantém a lista inalterada até conseguir adicionar um novo valor.
    Terminação: O laço externo executa n iterações, enquanto o interno termina após uma conversão válida.
                Assim, a conclusão depende de o usuário fornecer entradas válidas.
    Corretude: Cada valor aceito é convertido para float e adicionado uma única vez. Ao final, a lista
               contém exatamente n elementos válidos.
    Custo: Para n entradas válidas, o tempo é Θ(n), desconsiderando tentativas inválidas e o tempo de
           interação. O espaço auxiliar também é Θ(n), devido ao armazenamento dos valores.
"""
def lista(n):
    dados = []
    for i in range(n):
        while True:
            try:
                valor = float(input(f"{i+1}º valor da lista: "))
                dados.append(valor)
                break
            except ValueError:
                print("Entrada inválida. Digite um número decimal (Use ponto para separar)")
    return dados
"""
    Parte 4: Execução principal, validação e apresentação dos resultados

    Previsão: Solicitar uma quantidade positiva de valores, receber os dados, executar os cálculos
              estatísticos e apresentar os resultados formatados.
    Invariante: Enquanto a quantidade informada for inválida, o programa solicita uma nova entrada.
                Após a validação, n permanece positivo e determina a quantidade de dados coletados.
    Terminação: O laço principal termina após receber uma quantidade válida, coletar os dados e apresentar
                os resultados. A execução depende de entradas válidas e recursos computacionais suficientes.
    Corretude: A validação garante que n seja um inteiro positivo. As funções seguintes recebem a quantidade
               correta de valores, calculam os indicadores estatísticos e apresentam os resultados
               correspondentes.
    Custo: A coleta dos dados exige Θ(n). O processamento estatístico apresenta Θ(n²) no caso médio
           e pior caso, devido ao Insertion Sort, e Θ(n) no melhor caso. O espaço auxiliar é O(n).
"""
if __name__ == "__main__":
    while True:
        try:
            n = int(input("Insira a quantidade de valores inteiros para dados: "))
            if n > 0:
                resultado = resumo_estatistico(lista(n))
                print(f"Maior:   {resultado['maior']}")
                print(f"Menor:   {resultado['menor']}")
                print(f"Média:   {resultado['media']:.4f}")
                print(f"Mediana: {resultado['mediana']:.4f}")
                break
            print("Entrada inválida. Insira um número inteiro positivo.")
        except ValueError:
            print("Entrada inválida. Insira um número inteiro positivo.")