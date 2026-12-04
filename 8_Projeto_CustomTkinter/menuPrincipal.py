
import customtkinter as ctk
import calculadora
import cotacaoFrete


def abrirMenu():

    # Configuração do tema
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    # Janela principal
    janela = ctk.CTk()
    janela.geometry("480x450")
    janela.title("COTA - FRETE")
    janela.resizable(False, False)

    janela.configure(fg_color="#1C1C1C")

    # Título
    titulo = ctk.CTkLabel(
        janela,
        text="COTA - FRETE",
        font=("Roboto", 25, "bold"),
        text_color="#00CFE8"
    )
    titulo.pack(pady=(35, 10))

    # Menu principal
    menuPrincipal = ctk.CTkLabel(
        janela,
        text="Menu Principal",
        font=("Roboto", 20, "bold"),
        text_color="#FFFFFF"
    )
    menuPrincipal.pack(pady=(35, 30))

    # Botão Calculadora
    botao = ctk.CTkButton(
        janela,
        text="Calculadora",
        width=250,
        height=42,
        command=calculadora.abrirCalculadora,
        corner_radius=8,
        font=("Roboto", 17, "bold"),
        fg_color="#245A91",
        hover_color="#3176B8"
    )
    botao.pack(pady=12)

    # Botão Cotação de Frete
    botao = ctk.CTkButton(
        janela,
        text="Cotação de Frete",
        width=250,
        height=42,
        command=cotacaoFrete.abrirCotacao,
        corner_radius=8,
        font=("Roboto", 17, "bold"),
        fg_color="#245A91",
        hover_color="#3176B8"
    )
    botao.pack(pady=12)

    # Botão Sair
    botao = ctk.CTkButton(
        janela,
        text="Sair",
        width=250,
        height=42,
        font=("Roboto", 17, "bold"),
        fg_color="#D71920",
        hover_color="#A81016",
        command=janela.destroy
    )
    botao.pack(pady=12)

    janela.mainloop()
