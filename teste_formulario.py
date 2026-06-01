import tkinter as tk
from tkinter import messagebox

print("RODANDO TESTE_FORMULARIO.PY")

def enviar():
    nome = entry_nome.get()
    cpf = entry_cpf.get()
    telefone = entry_telefone.get()

    if nome == "" or cpf == "" or telefone == "":
        messagebox.showwarning("Aviso", "Preencha todos os campos!")
        return

    messagebox.showinfo(
        "Dados",
        f"Nome: {nome}\nCPF: {cpf}\nTelefone: {telefone}"
    )

def limpar():
    entry_nome.delete(0, tk.END)
    entry_cpf.delete(0, tk.END)
    entry_telefone.delete(0, tk.END)

def criar_campo(container, texto, linha):
    label = tk.Label(
        container,
        text=texto,
        bg="white",
        fg="black",
        font=("Arial", 13, "bold"),
        width=10,
        anchor="w"
    )
    label.grid(row=linha, column=0, pady=10, sticky="w")

    borda = tk.Frame(
        container,
        bg="black"
    )
    borda.grid(row=linha, column=1, pady=10, padx=(10, 0), sticky="w")

    entry = tk.Entry(
        borda,
        width=24,
        bg="white",
        fg="black",
        insertbackground="black",
        font=("Arial", 13),
        relief="flat"
    )
    entry.pack(padx=2, pady=2, ipady=4)

    return entry

root = tk.Tk()
root.title("Formulário de Cadastro")
root.geometry("1200x800")
root.configure(bg="white")

container = tk.Frame(
    root,
    bg="white",
    padx=30,
    pady=25
)
container.pack(fill="both", expand=True)

titulo = tk.Label(
    container,
    text="Cadastro de Cliente",
    bg="black",
    fg="white",
    font=("Arial", 16, "bold"),
    padx=10,
    pady=8
)
titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20), sticky="ew")

entry_nome = criar_campo(container, "Nome:", 1)
entry_cpf = criar_campo(container, "CPF:", 2)
entry_telefone = criar_campo(container, "Telefone:", 3)

frame_botoes = tk.Frame(container, bg="white")
frame_botoes.grid(row=4, column=0, columnspan=2, pady=25)

botao_enviar = tk.Button(
    frame_botoes,
    text="Enviar",
    command=enviar,
    bg="#4CAF50",
    fg="white",
    activebackground="#45a049",
    activeforeground="white",
    font=("Arial", 12, "bold"),
    width=12
)
botao_enviar.pack(side="left", padx=10)

botao_limpar = tk.Button(
    frame_botoes,
    text="Limpar",
    command=limpar,
    bg="#f44336",
    fg="white",
    activebackground="#d32f2f",
    activeforeground="white",
    font=("Arial", 12, "bold"),
    width=12
)
botao_limpar.pack(side="left", padx=10)

root.mainloop()