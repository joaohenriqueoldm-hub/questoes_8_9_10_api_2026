def main():
    votos_validos = 0
    votos_brancos = 0
    votos_nulos = 0
    votos_c1 = 0
    votos_c2 = 0
    votos_c3 = 0
    votos_c4 = 0

    while True:
        print("""
        ***Menu Urna***
            Opções:
        1 - Votar
        2 - Resultado
        3 - Encerrar
        """)
        
        opcao = input("Digite a opção: ")

        if opcao == "1":
            voto = input("Digite seu voto: ")

            if voto == "0":
                votos_nulos += 1
            elif voto == "1":
                votos_validos += 1
                votos_c1 += 1
            elif voto == "2":
                votos_validos += 1
                votos_c2 += 1
            elif voto == "3":
                votos_validos += 1
                votos_c3 += 1
            elif voto == "4":
                votos_validos += 1
                votos_c4 += 1
            elif voto == "5":
                votos_brancos += 1
        elif opcao == "2":
            print("###RESULTADO DA ELEIÇÃO###")
            print(f"""
    Votos Válidos: {votos_validos}
    Votos Brancos: {votos_brancos}
    Votos Nulos: {votos_nulos}""")
            porcentagem = percentual(votos_validos, votos_c1, votos_c2, votos_c3, votos_c4)
            vencedor = candidatos(votos_c1, votos_c2, votos_c3, votos_c4)
            turno = segundo_turno(votos_validos, votos_c1, votos_c2, votos_c3, votos_c4)
            print(vencedor)
            if vencedor == "Houve Empate":
                vencedores = empate(votos_c1, votos_c2, votos_c3, votos_c4)
                print(vencedores)
            print(turno)

            # Professor pelo que eu entendi cada vez que acontece a votação e o resultado é exibido 
            # os votos que forem contabilizados depois já fazem parte de uma nova votação né? Então 
            # eu coloquei as variáveis aqui no final para que quando o resultado for exibido
            # elas sejam resetadas pra que os votos não acabem sendo contabilizados novamente 
            # na próxima eleição realizada pelo programa. Espero que dê pra entender.
            votos_validos = 0
            votos_brancos = 0
            votos_nulos = 0
            votos_c1 = 0
            votos_c2 = 0
            votos_c3 = 0
            votos_c4 = 0
            
        elif opcao == "3":
            print("O programa (ELEIÇÃO) foi finalizado.")
            break
        
        
def candidatos(v1, v2, v3, v4):
    resultado = ""

    if v1 > v2 and v1 > v3 and v1 > v4:
        resultado = "O Candidato 1 Venceu"
    elif v1 > v2 and v1 > v3 and v1 > v4:
        resultado = "O Candidato 2 Venceu"
    elif v1 > v2 and v1 > v3 and v1 > v4:
        resultado = "O Candidato 3 Venceu"
    elif v1 > v2 and v1 > v3 and v1 > v4:
        resultado = "O Candidato 4 Venceu"
    elif v1 == v2 or v1 == v3 or v1 == v4 or v2 == v3 or v2 == v4 or v3 == v4:
        resultado = "Houve Empate"

    return resultado


def empate(v1, v2, v3, v4):
    resultado = ""

    if v1 == v2 and v1 == v3 and v1 == v4:
        resultado = "entre os 4 candidatos"
    elif v1 == v2 and v1 == v3:
        resultado = "entre os candidatos 1, 2 e 3"
    elif v1 == v2 and v1 == v4:
        resultado = "entre os candidatos 1, 2 e 4"
    elif v1 == v3 and v1 == v4:
        resultado = "entre os candidatos 1, 3 e 4"
    elif v2 == v3 and v2 == v4:
        resultado = "entre os candidatos 2, 3 e 4"
    elif v1 == v2:
        resultado = "entre o candidato 1 e 2"
    elif v1 == v3:
        resultado = "entre o candidato 1 e 3"
    elif v1 == v4:
        resultado = "entre o candidato 1 e 4"
    elif v2 == v3:
        resultado = "entre o candidato 2 e 3"
    elif v2 == v4:
        resultado = "entre o candidato 2 e 4"
    elif v3 == v4:
        resultado = "entre o candidato 3 e 4"

    return resultado
    

def percentual(vv, v1, v2, v3, v4):
    pc1 = (v1 / vv) * 100
    pc2 = (v2 / vv) * 100
    pc3 = (v3 / vv) * 100
    pc4 = (v4 / vv) * 100

    print(f"""
    Percentual dos Votos de Cada Candidato
    Candidato 1: {pc1:.1f}%
    Candidato 2: {pc2:.1f}%
    Candidato 3: {pc3:.1f}%
    Candidato 4: {pc4:.1f}%""")


def segundo_turno(vv, v1, v2, v3, v4):
    pc1 = (v1 / vv) * 100
    pc2 = (v2 / vv) * 100
    pc3 = (v3 / vv) * 100
    pc4 = (v4 / vv) * 100

    resultado = ""
    if pc1 > 50 or pc2 > 50 or pc3 > 50 or pc4 > 50:
        resultado = "Não será necessário segundo turno"
    else:
        resultado = f"Será necessário segundo turno, pois nenhum dos candidatos venceu com mais de 50% dos votos"
    
    return resultado


main()