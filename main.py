import tkinter as tk
from tkinter import ttk
from tkinter import Scrollbar
import sqlite3


root = tk.Tk()
class Funcs():

    def limpartela(self):
        self.entry_1.delete(0, tk.END )
        self.entry_2.delete(0, tk.END )
        self.entry_3.delete(0, tk.END )
    def var(self):
        self.livros = self.entry_1.get()
        self.autor = self.entry_2.get()
        self.ano = self.entry_3.get()
    def Conect_bd(self):
        self.conn = sqlite3.connect("Livros.bd")
        self.cursor = self.conn.cursor()
        print("conectado")
    def desconectar(self):
        self.conn.close()
        print('desconectado')
    def montar_tabelas(self):
        self.Conect_bd()

        ##criação da tabela

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Livros (
                nome_livros CHAR(40) NOT NULL,
                autor INTEGER(20),
                ano CHAR(30)
           );
        """)
        self.conn.commit()
        self.desconectar()
    def add_livros(self):

        self.var()
        self.Conect_bd()
        self.cursor.execute(""" INSERT INTO Livros (nome_livros, autor, ano)
                            VALUES (?, ?, ?)""", (self.livros, self.autor, self.ano))

        self.conn.commit()
        self.desconectar()
        self.select_lista()
        self.limpartela()
    def select_lista(self):
        self.listalivros.delete(*self.listalivros.get_children())
        self.Conect_bd()
        lista = self.cursor.execute(""" SELECT nome_livros, autor, ano FROM livros ORDER BY autor DESC""")

        for i in lista:
            self.listalivros.insert("", tk.END, values=i)

        self.desconectar()
    def duploclick(self, event):
        self.limpartela()
        self.listalivros.selection()

        for n in self.listalivros.selection():
            col1, col2, col3 = self.listalivros.item(n, 'values')
            self.entry_1.insert(tk.END, col1)
            self.entry_2.insert(tk.END, col2)
            self.entry_3.insert(tk.END, col3)
    def deletar(self):
        self.var()
        self.Conect_bd()
        self.cursor.execute("""DELETE  FROM Livros WHERE nome_livros = ?""", (self.livros,))
        self.conn.commit()
        self.limpartela()
        self.select_lista()

        self.desconectar()
    def bucar(self):
        self.Conect_bd()
        self.listalivros.delete(*self.listalivros.get_children())
        self.entry_1.insert(tk.END, "%")
        livro = self.entry_1.get()

        self.cursor.execute("""SELECT nome_livros, autor, ano FROM Livros
                          WHERE nome_livros LIKE '%s' ORDER BY autor DESC""" % livro)
        buscalivro = self.cursor.fetchall()
        for i in buscalivro:
            self.listalivros.insert("", tk.END, values=i)
        self.limpartela()
        self.desconectar()
class App(Funcs):

    def __init__(self):
        self.root = root
        self.tela()
        self.frames()
        self.frame_2()
        self.Lista_de_livros()
        self.windegts()
        self.buttons()
        self.Conect_bd()
        self.desconectar()
        self.montar_tabelas()
        self.select_lista()

        root.mainloop()

    def tela(self):
        self.root.geometry("600x400")
        self.root.title("Cadastro de livros")
        self.root.config(bg="#F2F2F2")
        self.root.minsize(400,400)

    def frames(self):
        self.frame_1 = tk.Frame(root, bd=4, bg = "#1E90FF")
        self.frame_1.place(relx=0.02, rely=0.02, relwidth=0.96, relheight=0.46)
    def frame_2(self):
        self.frame_2 = tk.Frame(root, bd=4, bg = "#1E90FF")
        self.frame_2.place(relx=0.02, rely=0.50, relwidth=0.96, relheight=0.56)

    def buttons (self):
        self.buttons = tk.Button(self.frame_1, text="Cadastrar", command=self.add_livros)
        self.buttons.place(relx=0.7, rely=0.1, relwidth=0.2)
        self.buttons2 = tk.Button(self.frame_1, text="Buscar", command=self.bucar)
        self.buttons2.place(relx=0.7, rely=0.3, relwidth=0.2)
        self.buttons3 = tk.Button(self.frame_1, text="Deletar", command=self.deletar)
        self.buttons3.place(relx=0.7, rely=0.5, relwidth=0.2)
        self.buttons4 = tk.Button(self.frame_1, text="Limpar", command=self.limpartela)
        self.buttons4.place(relx=0.7, rely=0.7, relwidth=0.2)

    def windegts(self):
        # labels e entradas

        label1 = tk.Label(self.frame_1, text="Livro")
        label1.place(relx=0.1, rely=0.05, relwidth=0.2)
        self.entry_1 = tk.Entry(self.frame_1, bd=4)
        self.entry_1.place(relx=0.1, rely=0.20, relwidth=0.2)

        label2 = tk.Label(self.frame_1, text="Autor")
        label2.place(relx=0.1, rely=0.40, relwidth=0.2)
        self.entry_2 = tk.Entry(self.frame_1, bd=4)
        self.entry_2.place(relx=0.1, rely=0.55, relwidth=0.2)

        label3 = tk.Label(self.frame_1, text="Ano")
        label3.place(relx=0.1, rely=0.70, relwidth=0.2)
        self.entry_3 = tk.Entry(self.frame_1, bd=4)
        self.entry_3.place(relx=0.1, rely=0.85, relwidth=0.2)

    def Lista_de_livros(self):
        self.listalivros = ttk.Treeview(
            self.frame_2,
            columns=("col1", "col2", "col3"),
            show="headings",
            height=3
        )

        self.listalivros.heading("col1", text="NOME")
        self.listalivros.heading("col2", text="AUTOR")
        self.listalivros.heading("col3", text="ANO")

        self.listalivros.column("col1", width=150)
        self.listalivros.column("col2", width=120)
        self.listalivros.column("col3", width=120)

        self.listalivros.place(relx=0.01, rely=0.05, relwidth=0.95, relheight=0.8)

        self.scroollista = Scrollbar(self.frame_2, orient="vertical")
        self.scroollista.config(command=self.listalivros.yview)
        self.listalivros.configure(yscrollcommand = self.scroollista.set)
        self.scroollista.place(relx=0.965, rely=0.05, relheight=0.8)
        self.listalivros.bind("<Double-1>", self.duploclick)#bind: quando alguém fizer alguma interação com a lista
        #bind(duploclick-1, chama depois a função que deve aconter depois que vc clicar duas vezes)

App()
