import tkinter as tk # aqui estamos puxando a biblíoteca que faz aparecer as janelas, e dando um apelido chamdo
# tk para não precisar escrever tkinter, ai usamos tk 

print("RODANDO O ARQUIVO CERTO")

# O parêntese () significa chamada de função ou método.

# Por que o nome _criar_menu começa com _?
# Esse _ no começo é uma convenção.
# Em Python, quando um método começa com _, normalmente significa:
# Este método é interno. Ele foi feito para ser usado dentro da própria classe.

class TelaPrincipal: #molde

    # __init__ Ele é executado automaticamente quando você cria um objeto da classe.
    
    def __init__(self, janela): #método
            # self O self representa o próprio objeto que está sendo criado.
        self.janela = janela
            # self.janela é um atributo do objeto.
        self.janela.title("Sindec Beta v1")
        self.janela.geometry("400x300")
        self.janela.configure(bg="#ff0000") 
            # .configre serve para alterar configurações de um elemento.

        rotulo = tk.Label(self.janela, text="Bem-vindo ao Sindec Beta v1!", 
                          bg="#ffffff", fg="#000000", font=("Arial", 16)) 
        rotulo.pack(pady=20)
        
        # IMPORTANTE: Criamos o menu lateral PRIMEIRO para que ele ocupe toda a lateral esquerda
        self._criar_menu()

        # Agora criamos o conteúdo principal (Rótulo)
        # Ajustei a cor do texto (fg) para preto ("#000000") para não ficar invisível no fundo branco
        # tk.Label é um widget que exibe texto ou imagens.
        # O método pack() é usado para organizar os widgets na janela.

        # Corrige o bug do macOS onde a tela fica preta/vazia até redimensionar a janela
        self.janela.update()

    def _criar_menu(self): #metodo
    
        menu_barra = tk.Menu(self.janela) #cria a barra do menu
        #Crie uma barra de menu associada à janela principal e guarde isso na variável menu_barra.
        
        self.janela.config(menu=menu_barra) #coloca a barra do menu na janela
        
        menu_arquivo = tk.Menu(menu_barra, tearoff=0) #cria o menu "Arquivo"
        # tearoff desativa uma função antiga do tkinter que permitia “destacar” o menu da janela.
        
        menu_barra.add_cascade(label="Arquivo", menu=menu_arquivo) #adiciona o menu "Arquivo" à barra do menu
        # add_cascade é um método usado para adicionar um menu que abre opções embaixo.
        # label define o texto que aparece na barra de menu.
        
        menu_arquivo.add_command(label="Sair", command=self.janela.quit) #adiciona a opção "Sair" ao menu "Arquivo"
        # add_command adiciona uma opção clicável no menu.
        # comand=self.janela.quit Esse argumento define o que deve acontecer quando o usuário clicar na opção.

        #cria o frame do menu lateral, definindo sua cor e largura, e usando o pack para posicioná-lo à esquerda da janela principal.
        frame_menu = tk.Frame(self.janela, bg="#00ff8c", width=150)
        frame_menu.pack(side=tk.LEFT, fill=tk.Y)

        #cria um rótulo com o texto “Menu”, definindo sua cor de fundo, cor do texto e estilo da fonte, e o posiciona no topo do frame do menu. 
        tk.Label(frame_menu, text="Menu", bg="#2d6a4f", fg="white",
                 font=("Arial", 14, "bold")).pack(pady=20)
        
        # aqui cria a lista de botões
        botoes = ["Formulário","Consultar", "Mensagens"]
        
        #aqui cria os botões na tela
        for texto in botoes:
            tk.Button(frame_menu, text=texto, width=15).pack(pady=5)
    


janela = tk.Tk() #cria a janela principal do thinker
app = TelaPrincipal(janela) #cria a tela principal - chama self.janela = janela
janela.mainloop() #inicia o loop da janela
# O mainloop() inicia o loop principal da interface gráfica.
# Uma janela precisa ficar aberta esperando eventos, como:


