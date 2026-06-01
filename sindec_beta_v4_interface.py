
import tkinter as tk
from tkinter import messagebox

print("RODANDO O ARQUIVO CERTO")

class TelaPrincipal:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Sindec Beta v1")
        self.janela.geometry("800x600")
        self.janela.configure(bg="#FFFFFF")

        rotulo = tk.Label(self.janela, text="Bem-vindo ao Sindec Beta v1!",
                          bg="#ffffff", fg="#000000", font=("Arial", 16))
        rotulo.pack(pady=20)

        self._criar_menu()

    def _criar_menu(self):
        menu_barra = tk.Menu(self.janela)
        self.janela.config(menu=menu_barra)

        menu_arquivo = tk.Menu(menu_barra, tearoff=0)
        menu_barra.add_cascade(label="Arquivo", menu=menu_arquivo)
        menu_arquivo.add_command(label="Sair", command=self.janela.quit)

        frame_menu = tk.Frame(self.janela, bg="#d3d3d3", width=500, height=500)
        frame_menu.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(frame_menu, text="Menu",
                 font=("Arial", 14, "bold")).pack(pady=20)

        botoes = ["Formulário", "Consultar", "Mensagens", "Calendario"]

        # Criando os botões dinamicamente
        for texto in botoes:
            tk.Button(frame_menu, text=texto, width=15).pack(pady=5)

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

        # Nome
        tk.Label(self.janela, text="Nome:", bg="#f0f0f0").pack(pady=(20, 0))
        entry_nome = tk.Entry(self.janela, width=30, bg="white", relief="solid")
        entry_nome.pack(pady=5)

        # CPF
        tk.Label(self.janela, text="CPF:", bg="#f0f0f0").pack()
        entry_cpf = tk.Entry(self.janela, width=30, bg="white", relief="solid")
        entry_cpf.pack(pady=5)

        # Telefone
        tk.Label(self.janela, text="Telefone:", bg="#f0f0f0").pack()
        entry_telefone = tk.Entry(self.janela, width=30, bg="white", relief="solid")
        entry_telefone.pack(pady=5)

        # botoes
        frame_botoes2 = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes2.pack(pady=20)

        tk.Button(frame_botoes2, text="Enviar", width=12, command=enviar, bg="#4CAF50", fg="white").pack(side="left", pady=5)
        tk.Button(frame_botoes2, text="Limpar", width=12, command=limpar, bg="#4CAF50", fg="white").pack(side="left",
                                                                                                         pady=5)


janela = tk.Tk()
app = TelaPrincipal(janela)
janela.mainloop()