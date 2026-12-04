
import customtkinter as ctk


def abrirCotacao():

    # Função para calcular o frete
    def calcularFrete():

        try:
            distancia = float(
                entradaDistancia.get().replace(",", ".")
            )

            valorKm = float(
                entradaValor.get().replace(",", ".")
            )

            resultado = distancia * valorKm

            resultadoLabel.configure(
                text=f"Valor do Frete: R$ {resultado:.2f}"
            )

        except ValueError:
            resultadoLabel.configure(
                text="Digite valores válidos!"
            )

    # Janela
    janela = ctk.CTkToplevel()
    janela.geometry("400x400")
    janela.title("Cotação de Frete")
    janela.resizable(False, False)

    # Título
    titulo = ctk.CTkLabel(
        janela,
        text="COTAÇÃO DE FRETE",
        font=("Roboto", 23, "bold"),
        text_color="#00CFE8"
    )
    titulo.pack(pady=25)

    # Distância
    entradaDistancia = ctk.CTkEntry(
        janela,
        placeholder_text="Distância em KM",
        width=250,
        height=40
    )
    entradaDistancia.pack(pady=12)

    # Valor por KM
    entradaValor = ctk.CTkEntry(
        janela,
        placeholder_text="Valor por KM (R$)",
        width=250,
        height=40
    )
    entradaValor.pack(pady=12)

    # Botão calcular
    botao = ctk.CTkButton(
        janela,
        text="Calcular Frete",
        width=250,
        height=40,
        command=calcularFrete
    )
    botao.pack(pady=20)

    # Resultado
    resultadoLabel = ctk.CTkLabel(
        janela,
        text="Valor do Frete: R$ 0,00",
        font=("Roboto", 17, "bold")
    )
    resultadoLabel.pack(pady=15)
