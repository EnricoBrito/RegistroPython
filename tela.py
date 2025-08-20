from tkinter.ttk import *
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog as fd

from PIL import ImageTk, Image # import pillow

# tk calendar ---------------------------------------------
from tkcalendar import Calendar, DateEntry
from datetime import date

# import main
from main import *

# colors
co0 = "#2e2d2b"  # black
co1 = "#feffff"  # white  
co2 = "#e5e5e5"  # grey
co3 = "#00a095"  # green
co4 = "#403d3d"   # letter
co6 = "#003452"   # blue
co7 = "#ef5350"   # red

co6 = "#3C3E3F"   # blue
co8 = "#263238"   # + green
co9 = "#e9edf5"   # + green

# create windows ---------------------------------------------
janela = Tk()
janela.title("")
janela.geometry('810x535')
janela.configure(background=co1)
janela.resizable(width=FALSE, height=FALSE)

style = Style(janela)
style.theme_use("clam")

# creating frames ---------------------------------------------
frame_logo = Frame(janela, width=850, height=52, bg=co6)
frame_logo.grid(row=0, column=0, pady=0, padx=0, sticky=NSEW, columnspan=5)

frame_botoes = Frame(janela, width=100, height=200, bg=co1, relief=RAISED)
frame_botoes.grid(row=1, column=0, pady=1, padx=0, sticky=NSEW)

frame_detalhes = Frame(janela, width=800, height=100, bg=co1, relief=SOLID)
frame_detalhes.grid(row=1, column=1, pady=1, padx=10, sticky=NSEW)

frame_tabela = Frame(janela, width=800, height=100, bg=co1, relief=SOLID)
frame_tabela.grid(row=3, column=0, pady=0, padx=10, sticky=NSEW, columnspan=5)

# working for frame logo ---------------------------------------------
global imagem, imagem_string, l_imagem, caminho_imagem

# logo
app_lg = Image.open('logo.png')
app_lg = app_lg.resize((50, 50))
app_lg = ImageTk.PhotoImage(app_lg)
app_logo = Label(frame_logo, image=app_lg, text="  Student Management System", width=850, compound=LEFT, anchor=NW, font=('Verdana 15'), bg=co6, fg=co1)
app_logo.place(x=5, y=0)

# default user image
caminho_imagem = "user.png"  # define caminho padrão
imagem = Image.open(caminho_imagem)
imagem = imagem.resize((130, 130))
imagem = ImageTk.PhotoImage(imagem)
l_imagem = Label(frame_detalhes, image=imagem, bg=co1, fg=co4)
l_imagem.place(x=390, y=10)

# creating function para CRUD --------------------------------------

# def add
def adicionar():
    global imagem, imagem_string, l_imagem
    
    nome = e_nome.get()
    email = e_email.get()
    tel = e_tel.get()
    sexo = c_sexo.get()
    data = e_data_nascimento.get()
    endereco = e_endereco.get()
    curso = c_curso.get()
    img = imagem_string if 'imagem_string' in globals() else ''
    
    lista = [nome, email, tel, sexo, data, endereco, curso, img]
    
    # verify list = 0
    for i in lista:
        if i=='':
            messagebox.showerror('Error', 'Please fill in all fields')
            return
    
    # registering the values
    sistema_de_registro.register_student(lista)
    
    # deleting input fields
    e_nome.delete(0, END)
    e_email.delete(0, END)
    e_tel.delete(0, END)
    c_sexo.set('')
    e_data_nascimento.set_date(date.today())
    e_endereco.delete(0, END)
    c_curso.set('')
    
    # displaying values in a table
    mostrar_aluno()
    

# def search student
def procurar():
    global imagem, imagem_string, l_imagem

    if e_procurar.get() == "":
        messagebox.showerror('Error', 'Enter an ID to search')
        return

    try:
        id_aluno = int(e_procurar.get())
    except ValueError:
        messagebox.showerror('Error', 'ID must be a number')
        return

    dados = sistema_de_registro.search_student(id_aluno)
    if not dados:
        messagebox.showerror('Error', 'Student not found')
        return

    # limpar campos
    e_nome.delete(0, END)
    e_email.delete(0, END)
    e_tel.delete(0, END)
    c_sexo.set('')
    e_data_nascimento.set_date(date.today())
    e_endereco.delete(0, END)
    c_curso.set('')

    # preencher campos
    e_nome.insert(END, dados[1])
    e_email.insert(END, dados[2])
    e_tel.insert(END, dados[3])
    c_sexo.set(dados[4])
    e_data_nascimento.set_date(dados[5])
    e_endereco.insert(END, dados[6])
    c_curso.set(dados[7])

    # mostrar imagem do banco
    caminho_img_banco = dados[8]
    if caminho_img_banco:
        imagem_string = caminho_img_banco
        imagem = Image.open(caminho_img_banco)
        imagem = imagem.resize((130, 130))
        imagem = ImageTk.PhotoImage(imagem)
        l_imagem.configure(image=imagem)
        l_imagem.image = imagem


# function update        
def atualizar():
    global imagem, imagem_string, l_imagem
    
    id_aluno = int(e_procurar.get())
    
    if e_procurar.get() == "":
        messagebox.showerror('Error', 'Enter an ID to update')
        return

    try:
        id_aluno = int(e_procurar.get())
    except ValueError:
        messagebox.showerror('Error', 'ID must be a number')
        return
    
    nome = e_nome.get()
    email = e_email.get()
    tel = e_tel.get()
    sexo = c_sexo.get()
    data = e_data_nascimento.get()
    endereco = e_endereco.get()
    curso = c_curso.get()
    img = imagem_string if 'imagem_string' in globals() else ''
    
    lista = [nome, email, tel, sexo, data, endereco, curso, img, id_aluno]
    
    # verify list = 0
    for i in lista[1:]:  # skip id_aluno
        if i=='':
            messagebox.showerror('Error', 'Please fill in all fields')
            return
    
    # registering the values
    sistema_de_registro.update_student(lista)
    
    # deleting input fields
    e_nome.delete(0, END)
    e_email.delete(0, END)
    e_tel.delete(0, END)
    c_sexo.set('')
    e_data_nascimento.set_date(date.today())
    e_endereco.delete(0, END)
    c_curso.set('')
    
    mostrar_aluno()
    
    
def deletar():
    global imagem, iamgem_string, l_imagem
    
    #take id
    id__aluno = int(e_procurar.get())
    
    #deleting stundent
    
    sistema_de_registro.delete_student(id__aluno)
    
    e_nome.delete(0, END)
    e_email.delete(0, END)
    e_tel.delete(0, END)
    c_sexo.delete(0, END)
    e_data_nascimento.delete(0, END)
    e_endereco.delete(0, END)
    c_curso.delete(0, END)
    
    e_procurar.delete(0 ,END)
    
    #open image
    
    imagem = Image.open('user.png')
    imagem = imagem.resize((130, 130))
    imagem = ImageTk.PhotoImage(imagem)
    
    l_imagem = Label(frame_detalhes, image=imagem, bg=co1, fg=co4)
    l_imagem.place(x=390, y=10)
    
    mostrar_aluno()
        
        
        


# function choose image ---------------------------------------------
def escolher_imagem():
    global imagem, imagem_string, l_imagem
    caminho = fd.askopenfilename()
    if caminho:
        imagem_string = caminho
        imagem = Image.open(caminho)
        imagem = imagem.resize((130, 130))
        imagem = ImageTk.PhotoImage(imagem)
        if l_imagem:
            l_imagem.configure(image=imagem)
            l_imagem.image = imagem
        else:
            l_imagem = Label(frame_detalhes, image=imagem, bg=co1)
            l_imagem.place(x=390, y=10)
            
        botao_carregar.config(text='CHANGE PHOTO', width=20)


botao_carregar = Button(frame_detalhes, command=escolher_imagem, text='UPLOAD PHOTO', width=20, compound=CENTER, anchor=CENTER, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co6, fg=co1)
botao_carregar.place(x=390, y=160)

# creating input fields ---------------------------------------------
l_nome = Label(frame_detalhes, text="Name *", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_nome.place(x=4, y=10)
e_nome = Entry(frame_detalhes, width=30, justify='left', relief='solid')
e_nome.place(x=7, y=40)

l_email = Label(frame_detalhes, text="E-mail *", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_email.place(x=4, y=70)
e_email = Entry(frame_detalhes, width=30, justify='left', relief='solid')
e_email.place(x=7, y=100)

l_tel = Label(frame_detalhes, text="Phone *", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_tel.place(x=4, y=130)
e_tel = Entry(frame_detalhes, width=15, justify='left', relief='solid')
e_tel.place(x=7, y=160)

l_sexo = Label(frame_detalhes, text="Gender *", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_sexo.place(x=127, y=130)
c_sexo = ttk.Combobox(frame_detalhes, width=7, font=('Ivy 8 bold'), justify='center')
c_sexo['values'] = ('M', 'F', 'T')
c_sexo.place(x=130, y=160)

l_data_nascimento = Label(frame_detalhes, text="Date of Birth *", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_data_nascimento.place(x=220, y=70)
e_data_nascimento = DateEntry(frame_detalhes, width=18, justify='center', background='darkblue', foreground='white', borderwidth=2, year=2023)
e_data_nascimento.place(x=224, y=100)

l_endereco = Label(frame_detalhes, text="Address *", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_endereco.place(x=220, y=10)
e_endereco = Entry(frame_detalhes, width=20, justify='left', relief='solid')
e_endereco.place(x=224, y=40)

cursos = ["Software Engineering","Computer Science","Analysis and Systems","Cybersecurity","Data Science","Game Development","Web Design","Artificial Intelligence","Cloud Computing"]

l_curso = Label(frame_detalhes, text="Courses *", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_curso.place(x=220, y=130)
c_curso = ttk.Combobox(frame_detalhes, width=18, font=('Ivy 8 bold'), justify='center')
c_curso['values'] = cursos
c_curso.place(x=224, y=160)

# student table ---------------------------------------------
def mostrar_aluno():
    list_header = ['id', 'Name', 'E-mail', 'Phone', 'Gender', 'Date', 'Adress', 'Course']
    
    df_list = sistema_de_registro.view_all_students()
    
    for widget in frame_tabela.winfo_children():  # limpar tabela antiga
        widget.destroy()
    
    tree_aluno = ttk.Treeview(frame_tabela, selectmode="extended", columns=list_header, show="headings")
    
    # vertical scrollbar
    vsb = ttk.Scrollbar(frame_tabela, orient="vertical", command=tree_aluno.yview)
    
    # horizontal scrollbar
    hsb = ttk.Scrollbar(frame_tabela, orient="horizontal", command=tree_aluno.xview)
    
    tree_aluno.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
    tree_aluno.grid(column=0, row=1, sticky='nsew')
    vsb.grid(column=1, row=1, sticky='ns')
    hsb.grid(column=0, row=2, sticky='ew')
    frame_tabela.grid_rowconfigure(0, weight=12)
    
    hd = ["nw", "nw", "nw", "center", "center", "center", "nw", "nw"]
    h = [40, 80, 195, 90, 50, 90, 110, 210]
    
    for n, col in enumerate(list_header):
        tree_aluno.heading(col, text=col.title(), anchor=NW)
        tree_aluno.column(col, width=h[n], anchor=hd[n])
        
    for item in df_list:
        tree_aluno.insert('', 'end', values=item)

# search student ---------------------------------------------
frame_procurar = Frame(frame_botoes, width=40, height=55, bg=co1, relief=RAISED)
frame_procurar.grid(row=0, column=0, pady=10, padx=10, sticky=NSEW)

l_nome = Label(frame_procurar, text=" Search Student [Join ID]", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_nome.grid(row=0, column=0, pady=10, padx=0, sticky=NSEW)

e_procurar = Entry(frame_procurar, width=5, justify='center', relief='solid', font=('Ivy 10'))
e_procurar.grid(row=1, column=0, pady=10, padx=0, sticky=NSEW)

botao_procurar = Button(frame_procurar, command=procurar, text='Search', width=9, anchor=CENTER, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co1, fg=co0)
botao_procurar.grid(row=1, column=1, pady=10, padx=0, sticky=NSEW)

# buttons -------------------------------------------
app_img_adicionar = Image.open('add.png')
app_img_adicionar = app_img_adicionar.resize((20, 20))
app_img_adicionar = ImageTk.PhotoImage(app_img_adicionar)
app_adicionar = Button(frame_botoes, command=adicionar, image=app_img_adicionar, relief=GROOVE ,text=' Add', width=100, compound=LEFT, overrelief=RIDGE, font=('Ivy 10'), bg=co1, fg=co0)
app_adicionar.grid(row=1, column=0, pady=5, padx=10, sticky=NSEW)

app_img_atualizar = Image.open('update.png')
app_img_atualizar = app_img_atualizar.resize((20, 20))
app_img_atualizar = ImageTk.PhotoImage(app_img_atualizar)
app_atualizar = Button(frame_botoes, command=atualizar, image=app_img_atualizar, relief=GROOVE ,text=' Update', width=100, compound=LEFT, overrelief=RIDGE, font=('Ivy 10'), bg=co1, fg=co0)
app_atualizar.grid(row=2, column=0, pady=5, padx=10, sticky=NSEW) 

app_img_deletar = Image.open('delete.png')
app_img_deletar = app_img_deletar.resize((20, 20))
app_img_deletar = ImageTk.PhotoImage(app_img_deletar)
app_deletar = Button(frame_botoes,command=deletar, image=app_img_deletar, relief=GROOVE ,text=' Delete', width=100, compound=LEFT, overrelief=RIDGE, font=('Ivy 10'), bg=co1, fg=co0)
app_deletar.grid(row=3, column=0, pady=5, padx=10, sticky=NSEW) 

# line to separate
l_linha = Frame(janela, width=1, height=210, bg="grey")
l_linha.place(x=236, y=59)

# call table
mostrar_aluno()
janela.mainloop()
