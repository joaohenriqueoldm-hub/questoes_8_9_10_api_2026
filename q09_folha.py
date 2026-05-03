def main():
    N = obter_inteiro("Digite o número de funcionários: ")

    valor_folha = 0
    maior_salario = 0
    menor_salario = 0

    for i in range(N):
        print(f"Funcionário Nº{i + 1}")
        nome = input("Nome do funcionário: ")
        salario_bruto = obter_real("Salário bruto: ")
        horas_extras = obter_inteiro("Quantidade de horas extras: ")
        inss = valor_inss(salario_bruto)
        vale_ref = vale_refeicao(salario_bruto)
        valor_he = valor_horas_extras(salario_bruto, horas_extras)
        salario_liquido = calcular_salario(salario_bruto, inss, vale_ref, valor_he)
        valor_folha += salario_liquido
        if menor_salario == 0 or salario_liquido < menor_salario:
            menor_salario = salario_liquido
        if maior_salario == 0 or salario_liquido > maior_salario:
            maior_salario = salario_liquido
        

        print(f"""
        --- EXTRATO: {nome} ---
        Salário Bruto: R$ {salario_bruto:.2f}
        Horas Extras: R$ {valor_he:.2f} ({horas_extras}h)
        INSS: R$ {inss:.2f}
        Vale Refeição: R$ {vale_ref:.2f}
        Salário Líquido: R$ {salario_liquido:.2f}
        ------------------------
""")

    print(f"""
    RESUMO DA FOLHA DE PAGAMENTO
    Valor Total da Folha: R$ {valor_folha:.2f}
    Maior Salário Líquido: R$ {maior_salario:.2f}
    Menor Salário Líquido: R$ {menor_salario:.2f} 
""")


def obter_inteiro(texto):
    while True:
        try:
            inteiro = int(input(texto))
            if inteiro > 0:
                return inteiro
            else:
                print("Digite um valor positivo")
        except:
            print("Entrada inválida")


def obter_real(texto):
    while True:
        try:
            real = float(input(texto))
            if real > 0:
                return real
            else:
                print("Digite um valor positivo")
        except:
            print("Entrada inválida")


def valor_inss(salario_bruto):
    inss = salario_bruto * 0.11
    return inss


def vale_refeicao(salario_bruto):
    vale = 0
    if salario_bruto > 2000:
        vale = 150
    return vale


def valor_horas_extras(salario_bruto, horas_extras):
    horas = salario_bruto / 220
    valor_horas = horas * 1.5
    valor_total = valor_horas * horas_extras
    return valor_total


def calcular_salario(bruto, inss, vr, vhe):
    total = bruto + vhe
    liquido = total - inss - vr
    return liquido


main()