import tkinter as tk
from tkinter import messagebox

import sys; print(sys.executable)

def enviar():
    nome = entry_nome.get()
    cpf = entry_cpf.get()
    telefone = entry_telefone.get()
    
    if not nome or not cpf or not telefone:
        messagebox.showwarning("Aviso", "Preencha todos os campos!")
        return
    
    messagebox.showinfo("Dados", f"Nome: {nome}\nCPF: {cpf}\nTelefone: {telefone}")

def limpar():
    entry_nome.delete(0, tk.END)
    entry_cpf.delete(0, tk.END)
    entry_telefone.delete(0, tk.END)

root = tk.Tk()
root.title("Formulário de Cadastro")
root.config(bg="#f0f0f0")

# Nome
tk.Label(root, text="Nome:", bg="#f0f0f0").pack(pady=(20, 0))
entry_nome = tk.Entry(root, width=30, bg="white", relief="solid")
entry_nome.pack(pady=5)

# CPF
tk.Label(root, text="CPF:", bg="#f0f0f0").pack()
entry_cpf = tk.Entry(root, width=30, bg="white", relief="solid")
entry_cpf.pack(pady=5)

# Telefone
tk.Label(root, text="Telefone:", bg="#f0f0f0").pack()
entry_telefone = tk.Entry(root, width=30, bg="white", relief="solid")
entry_telefone.pack(pady=5)

# Botões
frame_botoes = tk.Frame(root, bg="#f0f0f0")
frame_botoes.pack(pady=20)

tk.Button(frame_botoes, text="Enviar", width=12, command=enviar, bg="#4CAF50", fg="white").pack(side="left", padx=5)
tk.Button(frame_botoes, text="Limpar", width=12, command=limpar, bg="#f44336", fg="white").pack(side="left", padx=5)

root.mainloop()