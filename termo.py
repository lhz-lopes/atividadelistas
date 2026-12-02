
import tkinter as tk
import random

# Configurações
janela = tk.Tk()
janela.title("DESAFIO SECRETO")
janela.geometry("650x550")
janela.configure(bg="#111126")
janela.resizable(False, False)

numero_secreto = 0
tentativas = 0
pontos = 100


def iniciar():
    global numero_secreto, tentativas, pontos

    numero_secreto = random.randint(1, 100)
    tentativas = 0
    pontos = 100

    menu.pack_forget()
    jogo.pack(fill="both", expand=True)

    entrada.delete(0, tk.END)
    resultado.config(text="Estou pensando em um número...")
    tentativas_label.config(text="Tentativas: 0")
    pontos_label.config(text="Pontos: 100")


def verificar():
    global tentativas, pontos

    try:
        numero = int(entrada.get())
    except ValueError:
        resultado.config(text="Digite um número válido!")
        return

    if numero < 1 or numero > 100:
        resultado.config(text="Digite um número entre 1 e 100!")
        return

    tentativas += 1
    pontos = max(0, pontos - 5)

    tentativas_label.config(
        text=f"Tentativas: {tentativas}"
    )

    pontos_label.config(
        text=f"Pontos: {pontos}"
    )

    if numero == numero_secreto:
        resultado.config(
            text=f"VOCÊ ACERTOU! 🎉\n"
                 f"Número: {numero_secreto}\n"
                 f"Pontuação: {pontos + 5}",
            fg="#00FF99"
        )
        entrada.config(state="disabled")
        botao.config(state="disabled")
        novamente.pack(pady=20)

    elif numero < numero_secreto:
        resultado.config(
            text="O número secreto é MAIOR!",
            fg="#00CCFF"
        )

    else:
        resultado.config(
            text="O número secreto é MENOR!",
            fg="#FF6688"
        )

    entrada.delete(0, tk.END)


def voltar_menu():
    jogo.pack_forget()
    menu.pack(fill="both", expand=True)


def novo_jogo():
    entrada.config(state="normal")
    botao.config(state="normal")
    novamente.pack_forget()
    iniciar()


# MENU PRINCIPAL
menu = tk.Frame(janela, bg="#111126")

tk.Label(
    menu,
    text="🎮",
    font=("Arial", 55),
    bg="#111126"
).pack(pady=25)

tk.Label(
    menu,
    text="DESAFIO SECRETO",
    font=("Arial", 30, "bold"),
    fg="#00CCFF",
    bg="#111126"
).pack()

tk.Label(
    menu,
    text="Consegue descobrir o número?",
    font=("Arial", 14),
    fg="white",
    bg="#111126"
).pack(pady=15)

tk.Button(
    menu,
    text="▶ JOGAR",
    font=("Arial", 16, "bold"),
    bg="#7138E8",
    fg="white",
    width=20,
    height=2,
    command=iniciar
).pack(pady=30)

tk.Label(
    menu,
    text="Escolha um número de 1 até 100",
    font=("Arial", 11),
    fg="#8888AA",
    bg="#111126"
).pack()


# TELA DO JOGO
jogo = tk.Frame(janela, bg="#111126")

tk.Label(
    jogo,
    text="DESAFIO SECRETO",
    font=("Arial", 25, "bold"),
    fg="#00CCFF",
    bg="#111126"
).pack(pady=25)

tk.Label(
    jogo,
    text="Digite seu palpite:",
    font=("Arial", 15),
    fg="white",
    bg="#111126"
).pack(pady=10)

entrada = tk.Entry(
    jogo,
    font=("Arial", 24),
    justify="center",
    width=10,
    bg="#252542",
    fg="white",
    insertbackground="white"
)
entrada.pack(pady=10)

botao = tk.Button(
    jogo,
    text="VERIFICAR",
    font=("Arial", 13, "bold"),
    bg="#7138E8",
    fg="white",
    width=18,
    height=2,
    command=verificar
)
botao.pack(pady=15)

resultado = tk.Label(
    jogo,
    text="Estou pensando em um número...",
    font=("Arial", 15, "bold"),
    fg="white",
    bg="#111126",
    wraplength=550
)
resultado.pack(pady=20)

tentativas_label = tk.Label(
    jogo,
    text="Tentativas: 0",
    font=("Arial", 13),
    fg="#00CCFF",
    bg="#111126"
)
tentativas_label.pack()

pontos_label = tk.Label(
    jogo,
    text="Pontos: 100",
    font=("Arial", 13),
    fg="#00FF99",
    bg="#111126"
)
pontos_label.pack(pady=10)

novamente = tk.Button(
    jogo,
    text="JOGAR NOVAMENTE",
    font=("Arial", 12, "bold"),
    bg="#138A45",
    fg="white",
    command=novo_jogo
)

tk.Button(
    jogo,
    text="VOLTAR AO MENU",
    font=("Arial", 10),
    bg="#33334D",
    fg="white",
    command=voltar_menu
).pack(pady=15)

menu.pack(fill="both", expand=True)

janela.mainloop()

