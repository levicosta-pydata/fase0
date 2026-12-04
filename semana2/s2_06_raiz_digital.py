#   --- S2.06: Soma dos dígitos e raiz digital ---
"""
    Ideia: Somar sucessivamente os algarismos de um número natural até restar um único
           algarismo, sendo esse a sua raiz digital.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    Previsão: Calcular a raiz digital de um número natural, utilizando a propriedade 
              matemática da congruência módulo 9.
    Invariante: Antes da execução do laço, orig preserva o número natural original, 
                enquanto num representa um valor equivalente quanto à raiz digital 
                do número inicial, preservando num >= 0 e num <= orig.
    Terminação: O laço executa, no máximo, uma iteração, pois a expressão 
                (num - 1) % 9 + 1 transforma qualquer número positivo em
                um valor entre 1 e 9. Para num = 0, não há iteração.
    Custo: T(n) = Θ(1), pois o cálculo realiza, no máximo, uma iteração, com quantidade
           constante de operações aritméticas e comparações. A validação de entrada é 
           desconsiderada neste custo, pois depende da quantidade de tentativas do usuário.
"""
while True:
    try:
        num = int(input("Insira um número natural: "))
        if (num < 0):
            print("Entrada inválida. Por favor, tente novamente...")
            continue
        break
    except ValueError:
        print("Entrada inválida. Por favor, tente novamente...")

orig = num

while (num >= 10):
    num = (num - 1) % 9 + 1

print(f"A raiz digital do número {orig} é {num}")