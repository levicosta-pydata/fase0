#   --- S2.02: Fatorial iterativo e potência sem ** ---

"""
    Ideia: (1) Calcular o fatorial de um número natural qualquer (1 * 2 * ... * n);
           (2) Calcular a potência de base e expoente inteiros.
           Para ambos, a construção será baseada no uso de estruturas repetitivas e condicionais.
"""
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 1: Fatorial iterativo (por meio de laços) ---

    Previsão: Para n >= 0, calcular o fatorial de n, isto é, o produto de todos os inteiros de 1 até n.
    Invariante: Antes de cada iteração, fatorial == (i - 1)!, considerando que i representa o próximo
                fator a ser multiplicado. Após k iterações, fatorial == k!, para 0 <= k <= n. Portanto, 
                todos os fatores anteriores já foram multiplicados corretamente, sem omissão ou repetição.
    Terminação: O for percorre os valores de 1 até n, inclusive. Como o intervalo é finito, o laço executa
                exatamente n iterações e termina. Para n = 0, range(1, n+1) é vazio, portanto não há iterações.
    Custo: T(n) = Θ(n), pois o laço executa n vezes, realizando uma multiplicação e uma atribuição por 
           iteração. A validação de entrada é desconsiderada neste custo, pois depende da quantidade de
           tentativas do usuário.
"""
fatorial = 1

while True:
    try:
        n = int(input("Insira um valor natural para n: "))
        if (n < 0):
            print("Entrada inválida. Tente novamente...")
            continue
        break
    except ValueError:
        print("Entrada inválida. Tente novamente...")

for i in range(1, n+1):
    fatorial *= i

print(f"O fatorial de {n} corresponde a {n}! = {fatorial}\n")
# ---------------------------------------------------------------------------------------------------------------------
"""
    --- Parte 2: Potência sem ** (por meio de laços) ---
    (OBS.: Os valores de base ou expoente não serão necessariamente iguais ao valor de  n definido 
           anteriormente.)
    
    Previsão: Para uma base diferente de 0 e um expoente inteiro, calcular a potência por multiplicações 
              sucessivas, sem utilizar o operador **. Vemos as seguintes condições:
               # Para 'exp' > 0, multiplicar a base 'exp' vezes;
               # Para 'exp' < 0, multiplicar o inverso da base '|exp|' vezes;
               # Para 'exp' = 0 e 'base' != 0, o resultado será 1;
               # Para 'exp' qualquer e 'base' = 1, o resultado também será 1;
               # Para 'exp' = 0 e 'base' = 0, atribuir indeterminação matemática;
                 (Casos envolvendo base 0 são tratados separadamente)
    Invariante: Para 'exp' > 0, antes de cada iteração, 'resultado == base ^ k', em que k é a quantidade 
                de multiplicações já realizadas. Para 'exp' < 0, 'resultado == (1/base)^k == base^(-k)',
                em que k representa a quantidade de inversos multiplicados. Após k iterações, o resultado
                representa corretamente a potência parcial correspondente.
    Terminação: Se 'exp' > 0, o for percorre 'exp' iterações. Se 'exp' < 0, o for percorre '|exp|' iterações.
                Ambos os intervalos são finitos, portanto os laços terminam. Se 'exp' = 0 ou algum caso 
                especial de base 0 for detectado, não há execução do laço de multiplicação.
    Custo: T(exp) = Θ(|exp|), pois o número de iterações é proporcional ao valor absoluto do expoente. Para
           'exp' = 0 ou casos especiais, o custo é Θ(1). A validação de entrada é desconsiderada neste custo,
           pois depende da quantidade de tentativas do usuário.
"""
resultado = 1

while True:
    try:
        base = int(input("Insira um valor para a base: "))
        if (base < 0):
            print("Entrada inválida. Tente novamente...")
            continue
        break
    except ValueError:
        print("Entrada inválida. Tente novamente...")
while True:
    try:
        exp = int(input("Insira um valor inteiro para o expoente: "))
        break
    except ValueError:
        print("Entrada inválida. Tente novamente...")

if (base == 0) and (exp != 0):
    print("Potência de base 0 e expoente diferente de 0 sempre será 0.")
elif (base != 0) and (exp == 0):
    print("Potência de base diferente de 0 e expoente 0 sempre será 1.")
elif (base == 0) and (exp == 0):
    print("INDETERMINAÇÃO!")
else:
    if (exp > 0):
        for _ in range(exp):
            resultado *= base
    else:
        for _ in range((-1)*exp):
            resultado *= (1 / base)

    print(f"Potência mostrada: {base} ^ {exp} = {resultado}")
