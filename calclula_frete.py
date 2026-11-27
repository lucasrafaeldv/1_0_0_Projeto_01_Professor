
import mod_msg
import mod_inputs


def recebe_opcao():
    while True:
        mod_msg.msg_ct_aeroporto()
        opcao = mod_inputs.recebe_int("Digite uma opção: ")

        if opcao in (0, 1, 2, 3, 4, 5):
            break
        else:
            print("Opção inválida!\n")

    return opcao


def recebe_tipo_embal():
    while True:
        mod_msg.msg_recebe_embalagem()
        opcao_embal = mod_inputs.recebe_int("Digite sua opção: ")

        if opcao_embal in (0, 1, 2):
            break
        else:
            print("Opção inválida!\n")

    return opcao_embal


def escolhe_aeroporto(opcao):
    aeroporto = [
        "CONGONHAS/SP",
        "GUARULHOS/SP",
        "CAMPO DE MARTE/SP",
        "PINTO MARTINS/CE",
        "EDUARDO GOMES/AM"
    ]

    return aeroporto[opcao - 1]


def escolhe_distancia(opcao):
    distancia = [102, 112, 98, 2922, 6294]
    return distancia[opcao - 1]


def escolhe_opcao(opcao_embal):
    tipo = [
        "EMBALAGEM CAIXA PAPELÃO",
        "EMBALAGEM CONTAINER"
    ]

    return tipo[opcao_embal - 1]


def dados_caixa_papelao(distancia):
    y = mod_inputs.recebe_float("Digite a Altura em Metros: ")
    x = mod_inputs.recebe_float("Digite a Largura em Metros: ")
    z = mod_inputs.recebe_float("Digite a Profundidade em Metros: ")
    w = mod_inputs.recebe_float("Digite o peso em Kilos: ")

    f = 0.26
    d = distancia

    resultado = ((y * x * z * w) * (1 + f)) * (1 + (d * 9.8))

    return resultado

def dados_embal_container(distancia):
    y = mod_inputs.recebe_float("Digite a Altura em Metros: ")
    x = mod_inputs.recebe_float("Digite a Largura em Metros: ")
    z = mod_inputs.recebe_float("Digite a Profundidade em Metros: ")
    w = mod_inputs.recebe_float("Digite o peso em Kilos: ")

    f = 0.37
    d = distancia

    resultado = ((y * x * z * w) * (1 + f) * 1+(d *9.8))
    return resultado



def main():
    while True:
        opcao_embal = recebe_tipo_embal()

        if opcao_embal == 0:
            break

        opcao = recebe_opcao()

        if opcao == 0:
            break

        aeroporto = escolhe_aeroporto(opcao)
        distancia = escolhe_distancia(opcao)

        if opcao_embal == 1:
            resultado = dados_caixa_papelao(distancia)

            print("\n========== RESULTADO ==========")
            print("Embalagem: Caixa de Papelão")
            print("Aeroporto:", aeroporto)
            print("Distância:", distancia, "KM")
            print("Valor do frete:", resultado)
            print("================================\n")

        elif opcao_embal_container == 2:
            print("Cálculo para container ainda não implementado.")


if __name__ == "__main__":
    main()
