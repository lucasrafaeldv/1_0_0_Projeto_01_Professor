# Bibliotecas
# import customtkinter as ctk

import customtkinter as ctk
from PIL import Image
import menuPrincipal

EMAIL = 'usuario@example.com'
SENHA = 'senha123'


# Função para validar login
def validaLogin():

    emailDigitado = email.get()
    senhaDigitada = senha.get()

    if EMAIL == emailDigitado and SENHA == senhaDigitada:

        status.configure(
            text='Login bem-sucedido!',
            text_color='green'
        )

        janela.destroy()
        menuPrincipal.abrirMenu()

    else:

        status.configure(
            text='E-mail ou senha incorretos!',
            text_color='red'
        )


# Configuração do tema
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# Criando janela
janela = ctk.CTk()
janela.geometry("480x650")
janela.resizable(False, False)
janela.title("Login do Sistema")

# Título
titulo = ctk.CTkLabel(
    janela,
    text='Bem Vindo ao Sistema!',
    font=('Roboto', 21, 'bold')
)
titulo.pack(pady=40)

# Imagem
imagem = ctk.CTkImage(
    dark_image=Image.open('logo.png'),
    size=(200, 200)
)

visualizacao = ctk.CTkLabel(
    janela,
    image=imagem,
    text=''
)
visualizacao.pack(pady=10)

# Campo de e-mail
email = ctk.CTkEntry(
    janela,
    placeholder_text='Digite seu E-mail',
    width=250,
    height=40
)
email.pack(pady=10)

# Campo de senha
senha = ctk.CTkEntry(
    janela,
    placeholder_text='Digite sua Senha',
    width=250,
    height=40,
    show='*'
)
senha.pack(pady=10)

# Botão acessar
botao = ctk.CTkButton(
    janela,
    text='Acessar',
    width=250,
    height=40,
    font=('Roboto', 19, 'bold'),
    command=validaLogin
)
botao.pack(pady=20)

# Status do login
status = ctk.CTkLabel(
    janela,
    text='Aqui mostrará o Status!'
)
status.pack(pady=10)

# Executar
janela.mainloop()
