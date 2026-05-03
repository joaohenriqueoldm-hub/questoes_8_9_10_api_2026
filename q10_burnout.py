def main():
    N = obter_inteiro("Quantas pessoas responderão as perguntas? ")
    soma = 0
    maior_exaustao = 0
    nome_maior_exaustao = ""
    menor_realizacao = 0
    nome_menor_realizacao = ""
    for i in range(N):
        print(f"Pessoa Nº{i + 1}")
        nome = obter_texto("Digite seu nome: ")
        r_1 = obter_respostas("1. Sinto-me emocionalmente esgotado(a) pelos meus estudos/trabalho. ")
        r_2 = obter_respostas("2. Sinto-me esgotado(a) ao final de um dia de estudos/trabalho. ")
        r_3 = obter_respostas("3. Acordar de manhã e ter que enfrentar mais um dia me causa cansaço. ")
        r_4 = obter_respostas("4. Sinto que me tornei mais indiferente com as pessoas ao meu redor. ")
        r_5 = obter_respostas("5. Tenho me preocupado menos com o impacto do meu trabalho/estudo nas pessoas. ")
        r_6 = obter_respostas("6. Sinto que as pessoas ao meu redor me culpam por alguns dos seus problemas. ")
        r_7 = obter_respostas("7. Consigo lidar eficazmente com os problemas que surgem no meu dia a dia. ")
        r_8 = obter_respostas("8. Sinto que estou tendo uma influência positiva na vida das pessoas. ")
        r_9 = obter_respostas("9. Sinto-me estimulado(a) após trabalhar ou estudar com outras pessoas. ")
        escore_e_e = calcular_escores(r_1, r_2, r_3)
        soma += escore_e_e
        if maior_exaustao == 0 or escore_e_e > maior_exaustao:
            maior_exaustao = escore_e_e
            nome_maior_exaustao = nome
        escore_d = calcular_escores(r_4, r_5, r_6)
        soma += escore_d
        escore_r_p = calcular_escores(r_7, r_8, r_9)
        if menor_realizacao == 0 or escore_r_p < menor_realizacao:
            menor_realizacao = escore_r_p
            nome_menor_realizacao = nome
        class_e_e = classificar_dimensao(escore_e_e)
        class_d = classificar_dimensao(escore_d)
        class_r_p = classificar_dimensao_inverso(escore_r_p)
        exibir_laudo(nome, escore_e_e, escore_d, escore_r_p, class_e_e, class_d, class_r_p)

    media_burnout = soma / 6
    resumo(N, media_burnout, maior_exaustao, nome_maior_exaustao, menor_realizacao, nome_menor_realizacao)
        

def calcular_escores(r1, r2, r3):
    escore = (r1 + r2 + r3) / 3
    return escore


def classificar_dimensao(escore):
    classificacao = ""
    if escore >= 0 and escore <= 2:
        classificacao = "Baixo"
    elif escore >= 2.1 and escore <= 3.9:
        classificacao = "Moderado"
    elif escore >= 4 and escore <= 6:
        classificacao = "Alto"
    return classificacao

    
def classificar_dimensao_inverso(escore):
    classificacao = ""
    if escore >= 0 and escore <= 2:
        classificacao = "Alto"
    elif escore >= 2.1 and escore <= 3.9:
        classificacao = "Moderado"
    elif escore >= 4 and escore <= 6:
        classificacao = "Baixo"
    return classificacao


def exibir_laudo(nome, e_e, e_d, r_p, c_e_e, c_e_d, c_r_p):
    print(f"""
    ======== LAUDO: {nome} ========
    EXAUSTÃO EMOCIONAL: {e_e:.2f} -> {c_e_e}
    DESPERSONALIZAÇÃO : {e_d:.2f} -> {c_e_d}
    REALIZAÇÃO PESSOAL: {r_p:.2f} -> {c_r_p}
""")
    if c_e_e == "Baixo" and c_e_d == "Baixo":
        print("Atenção: 2 dimensão(ões) em nível crítico. Recomenda-se acompanhamento profissional.")
    elif c_e_e == "Baixo" and c_r_p == "Baixo":
        print("Atenção: 2 dimensão(ões) em nível crítico. Recomenda-se acompanhamento profissional.")
    elif c_e_d == "Baixo" and c_r_p == "Baixo":
        print("Atenção: 2 dimensão(ões) em nível crítico. Recomenda-se acompanhamento profissional.")
    elif c_e_e == "Baixo" or c_e_d == "Baixo" or c_r_p == "Baixo":
        print("Atenção: 1 dimensão(ões) em nível crítico.")


def resumo(n, media, maior, nome_ma, menor, nome_mn):
    print(f"""
    ======== RESUMO DO ESTUDO ========
    Respondentes       : {n}
    Maior Exaustão     : {nome_ma} {maior:.2f}
    Menor Realização   : {nome_mn} {menor:.2f}
    Média Geral Burnout: {media:.2f}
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


def obter_texto(instrucoes):
    while True:
        try:
            texto = input(instrucoes)
            if texto != "":
                return texto
            else:
                print("Nada foi digitado")   
        except:
            print("Entrada inválida")


def obter_respostas(instrucoes):
    while True:
        try:
            resposta = int(input(instrucoes))
            if resposta >= 0 and resposta <= 6:
                return resposta
            else:
                print("Digite um número de 0 a 6")   
        except:
            print("Entrada inválida")


main()