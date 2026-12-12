#   --- S3.06: Permutações únicas de um número com n dígitos, por recursão ---
"""
    Ideia: Gerar todas as permutações distintas dos algarismos de um número natural, evitando repetições 
           por meio de uma máscara de bits e utilizando recursão para construir cada permutação.

           OBS.: Como os resultados são armazenados em prefixo como inteiros, zeros à esquerda não são 
                 preservados na impressão. Por exemplo, a permutação 012 será exibida como 12, embora seja 
                 contabilizada como uma sequência distinta.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 1: Contagem dos algarismos:

    Previsão: Contar recursivamente a quantidade de algarismos de n, dividindo o número por 10 até alcançar 
              um único algarismo.
    Invariante: A cada chamada, n representa o número restante após a remoção dos algarismos já contabilizados.
    Terminação: Para n >= 0, a divisão inteira por 10 reduz o número até que n < 10, quando a função retorna 1.
    Corretude: Números de um algarismo possuem contagem 1. Para números maiores, cada divisão remove um algarismo, 
               somado à contagem recursiva dos algarismos restantes.
    Custo: Θ(d), sendo d a quantidade de algarismos de n. Espaço: Θ(d), devido às chamadas recursivas.
"""
def contar_digitos(n):
    if (n < 10):
        return 1
    return 1 + contar_digitos(n // 10)
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 2: Geração recursiva de permutações únicas:

    Previsão: Gerar todas as sequências distintas dos algarismos de n, adicionando um algarismo por etapa ao prefixo.
    Invariante: prefixo contém os algarismos já selecionados, enquanto n contém os algarismos ainda disponíveis. 
                A soma de seus comprimentos corresponde ao tamanho original.
    Terminação: Cada chamada recursiva reduz tamanho_restante em 1. A exploração interna também termina quando i alcança
                tamanho_restante. Assim, a recursão chega ao caso-base.
    Corretude: Cada posição disponível é explorada, mas a máscara de bits impede selecionar mais de uma vez o mesmo 
               algarismo naquele nível. Dessa forma, cada permutação distinta é gerada uma única vez e contabilizada.
    Custo: Depende da quantidade de prefixos explorados e das posições verificadas em cada nível. Para d algarismos e 
           U permutações únicas, o limite superior é O(d² * U). Espaço: Θ(d), devido à profundidade da recursão.
"""
def perm_unicas(n, prefixo=0, tamanho_restante=None):
    if (tamanho_restante is None):
        tamanho_restante = contar_digitos(n)

    if (tamanho_restante == 0):
        print(prefixo)
        return 1

    usados_neste_nivel = 0

    def explorar_posicoes(i, usados):
        if i == tamanho_restante:
            return 0

        potencia = 10 ** (tamanho_restante - 1 - i)
        digito = (n // potencia) % 10
        bit_digito = 1 << digito
        contagem = 0

        if ((usados & bit_digito) == 0):
            usados |= bit_digito

            esquerda = n // (potencia * 10)
            direita = n % potencia
            novo_n = esquerda * potencia + direita
            novo_prefixo = prefixo * 10 + digito
            contagem += perm_unicas(
                novo_n, novo_prefixo, tamanho_restante - 1
            )

        return contagem + explorar_posicoes(i+1, usados)
    return explorar_posicoes(0, usados_neste_nivel)
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 3: Validação de entrada e apresentação dos resultados:

    Previsão: Receber um número natural, gerar suas permutações únicas e apresentar a quantidade total encontrada.
    Invariante: Enquanto a entrada for inválida, o programa solicita um novo valor. Após uma entrada válida, total 
                armazena a quantidade de permutações geradas.
    Terminação: O laço termina quando o usuário fornece um inteiro não negativo. Caso contrário, continua solicitando 
                entrada.
    Corretude: A validação impede números negativos e entradas que não possam ser convertidas para inteiro. Em seguida, 
               a função gera as permutações e retorna sua quantidade.
    Custo: A validação custa Θ(1) por tentativa, desconsiderando o tamanho da representação textual da entrada. A geração 
           domina o custo total. A terminação do laço depende de uma entrada válida
"""
if __name__ == "__main__":
    while True:
        try:
            entrada = int(input("Insira um número natural para permutar: "))
            if (entrada < 0):
                print("Entrada inválida. Por favor, tente novamente...")
                continue
            print(f"Permutações únicas de {entrada}:")
            total = perm_unicas(entrada)
            print(f"Total: {total}")
            break
        except ValueError:
            print("Entrada inválida. Por favor, tente novamente...")