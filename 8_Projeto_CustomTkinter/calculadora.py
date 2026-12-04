
import customtkinter as ctk


def abrirCalculadora():

    # Função para calcular
    def calcular(operacao):

        try:
            numero1 = float(entrada1.get().replace(",", "."))
            numero2 = float(entrada2.get().replace(",", "."))

            if operacao == "+":
                resultado = numero1 + numero2

            elif operacao == "-":
                resultado = numero1 - numero2

            elif operacao == "*":
                resultado = numero1 * numero2

            elif operacao == "/":

                if numero2 == 0:
                    resultadoLabel.configure(
                        text="Não é possível dividir por zero!"
                    )
                    return

                resultado = numero1 / numero2

            resultadoLabel.configure(
                text=f"Resultado: {resultado:.2f}"
            )

        except ValueError:
            resultadoLabel.configure(
                text="Digite números válidos!"
            )

    # Janela
    janela = ctk.CTkToplevel()
    janela.geometry("400x470")
    janela.title("Calculadora")
    janela.resizable(False, False)

    # Título
    titulo = ctk.CTkLabel(
        janela,
        text="CALCULADORA",
        font=("Roboto", 23, "bold"),
        text_color="#00CFE8"
    )
    titulo.pack(pady=25)

    # Primeiro número
    entrada1 = ctk.CTkEntry(
        janela,
        placeholder_text="Digite o primeiro número",
        width=250,
        height=40
    )
    entrada1.pack(pady=10)

    # Segundo número
    entrada2 = ctk.CTkEntry(
        janela,
        placeholder_text="Digite o segundo número",
        width=250,
        height=40
    )
    entrada2.pack(pady=10)

    # Operações
    ctk.CTkButton(
        janela,
        text="Adição (+)",
        width=250,
        command=lambda: calcular("+")
    ).pack(pady=8)

    ctk.CTkButton(
        janela,
        text="Subtração (-)",
        width=250,
        command=lambda: calcular("-")
    ).pack(pady=8)

    ctk.CTkButton(
        janela,
        text="Multiplicação (*)",
        width=250,
        command=lambda: calcular("*")
    ).pack(pady=8)

    ctk.CTkButton(
        janela,
        text="Divisão (/)",
        width=250,
        command=lambda: calcular("/")
    ).pack(pady=8)

    # Resultado
    resultadoLabel = ctk.CTkLabel(
        janela,
        text="Resultado: 0",
        font=("Roboto", 17, "bold")
    )
    resultadoLabel.pack(pady=15)
