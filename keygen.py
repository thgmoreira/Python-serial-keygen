import tkinter as tk
import random
import string
import pyperclip

# Função para gerar o serial
def gerar_serial():
    letras = string.ascii_uppercase
    numeros = string.digits
    caracteres = letras + numeros
    serial = '-'.join(
        ''.join(random.choice(caracteres) for _ in range(4))
        for _ in range(4)
    )
    entrada.delete(0, tk.END)
    entrada.insert(0, serial)

# Função para copiar pro clipboard
def copiar_serial():
    serial = entrada.get()
    if serial:
        pyperclip.copy(serial)

# Janela principal
janela = tk.Tk()
janela.title("Keygen")
janela.geometry("300x150")
janela.resizable(False, False)

# Campo de texto
entrada = tk.Entry(janela, width=25, font=("Arial", 14), justify="center")
entrada.pack(pady=10)

# Botões
frame_botoes = tk.Frame(janela)
frame_botoes.pack()

btn_gerar = tk.Button(frame_botoes, text="G", command=gerar_serial, width=5, height=2, bg="green", fg="white")
btn_gerar.pack(side="left", padx=5)

btn_copiar = tk.Button(frame_botoes, text="C", command=copiar_serial, width=5, height=2, bg="blue", fg="white")
btn_copiar.pack(side="left", padx=5)

# Loop da interface
janela.mainloop()
