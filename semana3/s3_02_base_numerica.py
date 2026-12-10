#    --- Transformações de base numérica de 2 a 16 (matematicamente) ---
"""
    Ideia: Converter números decimais em representações diferentes de bases numéricas, utilizando
           divisões sucessivas e decomposição posicional.

           (1) Decimal para binário: obtém os restos das divisões sucessivas por 2 e os organiza 
               em ordem inversa.
           (2) Binário para decimal: utiliza a soma dos dígitos multiplicados pelas respectivas 
               potências de 2.
           (3) Decimal para bases de 2 a 16: generaliza a divisão sucessiva, utilizando os símbolos 
               de 0 a 9 e de A a F.
           (4) Bases de 2 a 16 para decimal: utiliza a decomposição posicional, validando cada 
               dígito conforme a base informada.
           (5) Testes interativos: recebe números naturais e executa as conversões, permitindo 
               encerrar o programa com 'sair'.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 1: Decimal para binário:

    Previsão: Transformar um número decimal natural em sua representação binária, utilizando os
              restos das divisões sucessivas por 2. Caso n = 0, retorna-se "0".
    Invariante: Se N representa o número original e k é a quantidade de divisões realizadas, então:
                N = binario * 2~k + n, considerando binario o valor numérico da string construída.
                Além disso, n é o quociente restante das divisões sucessivas.
    Terminação: n é um inteiro não negativo que diminui por meio da divisão inteira por 2. Para n > 0,
                o quociente eventualmente chega a 0.
    Corretude: Inicialmente, binario é vazio e n = N. A cada iteração, o resto é acrescentado à
               esquerda e n recebe o quociente da divisão, preservando o invariante. Ao final, os
               restos formam corretamente N em binário.
    Custo: T(n) = Θ(log n), pois são realizadas aproximadamente log_2(n) divisões. Entretanto, a 
           concatenação de strings pode elevar o custo total para Θ((log n)^2), no pior caso.
"""
def dec_para_bin(n: int) -> str:
    if (n == 0): 
        return "0"
    
    binario = ""
    
    while (n > 0):
        resto = n % 2
        binario = str(resto) + binario
        n //= 2
    return binario
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 2: Binário para Decimal:

    Previsão: Transformar uma representação binária em seu valor decimal, somando cada dígito 
              multiplicado pela potência de 2 correspondente à sua posição.
    Invariante: Após processar j caracteres, total contém o valor decimal dos j primeiros dígitos 
                processados, considerando suas posições originais. potencia indica o expoente
                correspondente ao próximo caractere.
    Terminação: O laço percorre uma string de tamanho fixo. A cada iteração, um caractere é processado 
                e potencia diminui em 1. Após len(texto) iterações, todos os caracteres foram processados.
    Corretude: Inicialmente, total = 0. A cada iteração, o dígito é multiplicado pela potência de 2 
               correspondente à sua posição e somado ao total. Ao final, a soma representa corretamente 
               o valor decimal.
    Custo: T(n) = Θ(n), considerando n = len(texto), pois cada caractere é processado uma única vez, 
           com quantidade constante de operações. Espaço auxiliar: Θ(1), desconsiderando a string de entrada.
"""
def bin_para_dec(binario: str) -> int:
    texto = binario.strip()
    if texto == "":    
        raise ValueError("Texto vazio")
    
    total = 0
    potencia = len(texto) - 1

    for caractere in texto:
        digito = int(caractere)
        total += digito * (2 ** potencia)
        potencia -= 1
    return total
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 3: Decimal para bases de 2 a 16:

    Previsão: Converter um número decimal natural para uma base entre 2 e 16, utilizando divisões 
              sucessivas e os símbolos de 0 a 9 e A a F. Caso n = 0, retorna-se "0".
    Invariante: Se N representa o número original, B é a base escolhida, k é a quantidade de divisões 
                realizadas e convertido representa o valor numérico da string construída, então:
                N = convertido * B^k + n, em que n é o quociente restante das divisões sucessivas.
    Terminação: n é um inteiro não negativo que diminui por meio da divisão inteira pela base B. Como 
                B >= 2, o quociente eventualmente chega a 0.
    Corretude: Inicialmente, convertido é vazio e n = N. A cada iteração, o resto é convertido em símbolo 
               e acrescentado à esquerda, preservando o invariante. Ao final, os restos formam corretamente 
               N na base B.
    Custo: T(n) = Θ(log_B n), considerando apenas as operações aritméticas. Devido à concatenação de 
           strings, o custo total pode chegar a Θ((log_B n)^2), no pior caso.
"""
digitos = "0123456789ABCDEF"

def dec_para_base(n: int, base: int) -> str:
    if base < 2 or base > 16:
        raise ValueError("A base deve estar entre 2 e 16.")
    if n == 0:
        return "0"
    
    convertido = ""

    while (n > 0):
        resto = n % base
        convertido = digitos[resto] + convertido
        n //= base
    return convertido
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 4: Bases de 2 a 16 para decimal:

    Previsão: transformar uma representação numérica de uma base entre 2 e 16 em seu valor decimal, 
              utilizando a decomposição posicional. Cada caractere é convertido em seu valor numérico 
              e multiplicado pela potência da base correspondente à sua posição.
    Invariante: após processar j caracteres, total contém a contribuição decimal dos j primeiros 
                dígitos, considerando suas posições originais. potencia indica o expoente correspondente 
                ao próximo caractere.
    Terminação: o laço percorre uma string de tamanho fixo. A cada iteração, um caractere é processado 
                e potencia diminui em 1. Após len(texto) iterações, todos os caracteres foram processados.
    Corretude: Inicialmente, total = 0. A cada iteração, o dígito validado é multiplicado pela potência 
               da base correspondente à sua posição. Ao final, a soma representa corretamente o valor 
               decimal original.
    Custo: T(n) = Θ(n), considerando n = len(texto), pois cada caractere é processado uma única vez. A 
           validação e a busca dos dígitos possuem custo constante, pois a tabela tem apenas 16 caracteres.
           Espaço auxiliar: Θ(1), desconsiderando a string de entrada.
"""
def base_para_dec(texto_numerico: str, base: int) -> int:
    if base < 2 or base > 16:
        raise ValueError("A base deve estar entre 2 e 16.")

    texto = texto_numerico.strip().upper()
    if texto == "":    
        raise ValueError("Número vazio.")

    total = 0
    potencia = len(texto) - 1

    for caractere in texto:
        digito = digitos.find(caractere)

        if (digito == -1 or digito >= base):
            raise ValueError(f"Dígito '{caractere}' inválido para a base {base}.")
        
        total += digito * (base ** potencia)
        potencia -= 1
    return total
# ---------------------------------------------------------------------------------------------------------------------
"""
    Parte 5: Testes interativos:

    Previsão: Receber números naturais até que o usuário digite 'sair'. Para cada número válido, realizar 
              as conversões decimal-binário, binário-decimal e decimal-bases 2 a 16-decimal, apresentando
              os resultados.
    Invariante: No início de cada repetição do while externo, todas as entradas anteriores já foram 
                processadas ou rejeitadas, e o programa permanece apto a receber uma nova entrada.
    Terminação: O programa encerra quando o usuário digita 'sair' após a normalização da entrada. Caso contrário, 
                o laço continua, permitindo novas entradas e repetindo o processo.
    Corretude: Cada entrada válida passa pelas funções de conversão e retorno. Como as conversões inversas 
               recuperam o valor original, os resultados são consistentes. Entradas inválidas são rejeitadas 
               ou tratadas.
    Custo: Para um número n, cada conversão possui custo proporcional à quantidade de dígitos de sua representação. 
           Como são testadas 15 bases, o custo total por entrada é O(log n), considerando a quantidade fixa 
           de bases e desconsiderando a concatenação. Com concatenação de strings, o pior caso pode chegar a
           O((log n)^2).
"""
while True:
    try:
        entrada = input("\nDigite um número natural n (ou 'sair' para encerrar): ")
        if entrada.strip().lower() == "sair":
            print("Encerrando testes...")
            break

        n = int(entrada)
        if (n < 0):
            print("Entrada inválida, pois n deve ser um número natural.")
            continue

        em_binario = dec_para_bin(n)
        em_decimal = bin_para_dec(em_binario)
        print("\n[Parte 1: Passagem entre decimal e binário]")
        print(f"{n} -> {em_binario} -> {em_decimal}")

        print(f"\n[Parte 2: Bases de 2 a 16]")
        for base in range(2, 17):
            convertido = dec_para_base(n, base)
            recuperado = base_para_dec(convertido, base)

            print(f"Base {base:2d}: {n} -> {convertido} -> {recuperado}")
    except ValueError as erro:
        print(f"Entrada inválida ({erro}). Tente novamente...")