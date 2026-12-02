
import tkinter as tk
from tkinter import messagebox
import random

FUNDO = "#10131C"
PAINEL = "#1C2230"
VERDE = "#00D68F"
BRANCO = "#FFFFFF"
CINZA = "#AAB2C0"
VERMELHO = "#FF5263"

saldo = 1000.00

janela = tk.Tk()
janela.title("LUIZ BET")
janela.geometry("700x700")
janela.configure(bg=FUNDO)
janela.resizable(False, False)

# CABEÇALHO
tk.Label(
    janela, text="LUIZ BET",
    font=("Arial", 35, "bold"),
    fg=VERDE, bg=FUNDO
).pack(pady=15)

tk.Label(
    janela, text="SIMULADOR DE FUTEBOL",
    font=("Arial", 12),
    fg=CINZA, bg=FUNDO
).pack()

# SALDO
saldo_label = tk.Label(
    janela,
    text="SALDO: R$ 1.000,00",
    font=("Arial", 22, "bold"),
    fg=VERDE, bg=PAINEL, pady=15
)
saldo_label.pack(fill="x", padx=30, pady=20)

# PARTIDA
tk.Label(
    janela,
    text="SÃO PAULO  X  CORINTHIANS",
    font=("Arial", 23, "bold"),
    fg=BRANCO, bg=FUNDO
).pack(pady=15)

tk.Label(
    janela,
    text="ESCOLHA O VENCEDOR",
    font=("Arial", 13, "bold"),
    fg=CINZA, bg=FUNDO
).pack()

escolha = tk.StringVar(value="São Paulo")

for time in ["São Paulo", "Empate", "Corinthians"]:
    tk.Radiobutton(
        janela,
        text=time,
        variable=escolha,
        value=time,
        font=("Arial", 14),
        fg=BRANCO,
        bg=FUNDO,
        selectcolor=PAINEL
    ).pack(pady=3)

# VALOR
tk.Label(
    janela,
    text="VALOR FICTÍCIO:",
    font=("Arial", 13, "bold"),
    fg=BRANCO, bg=FUNDO
).pack(pady=(15, 5))

entrada = tk.Entry(
    janela,
    font=("Arial", 17),
    justify="center",
    bg=PAINEL,
    fg=BRANCO,
    insertbackground=BRANCO
)
entrada.pack()

# RESULTADO
resultado = tk.Label(
    janela,
    text="AGUARDANDO APOSTA",
    font=("Arial", 16, "bold"),
    fg=CINZA, bg=FUNDO
)
resultado.pack(pady=20)

cotacoes = {
    "São Paulo": 2.50,
    "Empate": 3.00,
    "Corinthians": 2.50
}


# FUNÇÃO DE APOSTAR
def apostar():
    global saldo

    try:
        valor = float(entrada.get().replace(",", "."))
    except ValueError:
        messagebox.showerror("Erro", "Digite um valor válido!")
        return

    if valor <= 0:
        messagebox.showerror("Erro", "Digite um valor maior que zero!")
        return

    if valor > saldo:
        messagebox.showerror("Erro", "Saldo insuficiente!")
        return

    palpite = escolha.get()

    vencedor = random.choices(
        ["São Paulo", "Empate", "Corinthians"],
        weights=[35, 30, 35],
        k=1
    )[0]

    if palpite == vencedor:
        premio = valor * cotacoes[palpite]
        saldo += premio - valor

        resultado.config(
            text=f"VOCÊ GANHOU!\nResultado: {vencedor}\n"
                 f"Prêmio: R$ {premio:.2f}",
            fg=VERDE
        )

    else:
        saldo -= valor

        resultado.config(
            text=f"VOCÊ PERDEU!\nResultado: {vencedor}\n"
                 f"Perda: R$ {valor:.2f}",
            fg=VERMELHO
        )

    saldo_label.config(text=f"SALDO: R$ {saldo:.2f}")

    entrada.delete(0, tk.END)

    # Esconde apostar e mostra jogar novamente
    botao_apostar.pack_forget()
    botao_novamente.pack(pady=10)


# JOGAR NOVAMENTE
def jogar_novamente():
    resultado.config(
        text="NOVA RODADA!\nEscolha seu palpite.",
        fg=CINZA
    )

    entrada.delete(0, tk.END)
    escolha.set("São Paulo")

    botao_novamente.pack_forget()
    botao_apostar.pack(pady=10)


# BOTÃO APOSTAR
botao_apostar = tk.Button(
    janela,
    text="⚽ APOSTAR",
    font=("Arial", 18, "bold"),
    bg=VERDE,
    fg=FUNDO,
    width=20,
    height=2,
    command=apostar
)
botao_apostar.pack(pady=10)

# BOTÃO JOGAR NOVAMENTE
botao_novamente = tk.Button(
    janela,
    text="🔄 JOGAR NOVAMENTE",
    font=("Arial", 16, "bold"),
    bg="#2864D7",
    fg=BRANCO,
    width=22,
    height=2,
    command=jogar_novamente
)

tk.Label(
    janela,
    text="DINHEIRO 100% FICTÍCIO",
    font=("Arial", 9),
    fg=CINZA, bg=FUNDO
).pack(pady=10)

janela.mainloop()


