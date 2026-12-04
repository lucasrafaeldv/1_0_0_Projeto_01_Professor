# Instalar as seguintes bibliotecas antes de executar o código:
# pip install customtkinter
# pip install Pillow


# Importando a biblioteca customtkinter e definindo em ALIAS
import customtkinter as ctk  
from PIL import Image

EMAIL = 'usuario@example.com'
SENHA = 'senha123'

def validaLogin():
    # Aqui você pode colocar a lógica de validação do login
    emailDigitado = email.get()
    senhaDigitada = senha.get()

    if EMAIL == emailDigitado and SENHA == senhaDigitada:
        status.configure(text='Login bem-sucedido!', text_color='green')
    else:
        status.configure(text='E-mail ou senha incorretos!', text_color='red')

#definindo o tema da aparência da janela (light, dark ou system)
ctk.set_appearance_mode("dark")

# Definindo a cor padrão dos elementos
ctk.set_default_color_theme("dark-blue")

# Criando a janela (interface) Grafica principal
janela = ctk.CTk()

# Definindo o Dimensão da janela em pixels
janela.geometry("480x650") # 400 e a Largura
                           # 550 e a Altura

# Definindo o Título da janela
janela.title("Login do Sistema")

# Aqui fica os elementos da janela

#Titlo inserindo meu primeiro titulo
titulo = ctk.CTkLabel(janela, text='Bem Vindo ao Sistema!',font=('Roboto',21, 'bold'))
titulo.pack(pady=40)


# Carregado a imagem
imagem = ctk.CTkImage(dark_image=Image.open('logo.png'), size=(200, 200)) # Aqui você pode alterar o tamanho da imagem;

vizualizacao = ctk.CTkLabel(janela, image=imagem, text='') # Aqui você pode alterar o tamanho da imagem;
vizualizacao.pack(pady=10)

# Criando um Input para o e-mail
email = ctk.CTkEntry(janela, placeholder_text='Digite seu E-mail', width=250, height=40)
email.pack(pady=10)


#Criando um input para a senha
senha = ctk.CTkEntry(janela, placeholder_text='Digite sua Senha', width=250, height=40, show='*')
senha.pack(pady=10)


#Criado um botão para o login
botao = ctk.CTkButton(janela, text='Acessar', width=250, height=40, font=('Roboto', 19, 'bold'), command=validaLogin)
botao.pack(pady=20)


#criando o campo que mostrara o status de Login
status = ctk.CTkLabel(janela, text='Aqui mostrará o Status!')
status.pack(pady=10)

#Aqui acaba os elementos da janela

# Compila o Objeto da Janela
janela.mainloop()