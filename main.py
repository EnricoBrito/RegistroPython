import sqlite3
from tkinter import messagebox

class SistemaDeRegistro:
    def __init__(self):
        self.conn = sqlite3.connect('estudante.db')
        self.c = self.conn.cursor()
        self.create_table()
        
    def create_table(self):
        self.c.execute('''
            CREATE TABLE IF NOT EXISTS estudantes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL,
                tel TEXT NOT NULL,
                sexo TEXT NOT NULL,
                data_nascimento TEXT NOT NULL,
                endereco TEXT NOT NULL,
                curso TEXT NOT NULL,
                picture TEXT NOT NULL
            )
        ''')
        
    def register_student(self, estudante):
        # Verificando se o número de valores está correto
        # Agora precisa ser apenas 8 valores (sem o ID)
        if len(estudante) != 8:
            messagebox.showerror('Error', 'Register requires 8 values (without ID, it is automatic).')
            return
        
        # Inserindo sem o campo ID (id é AUTOINCREMENT)
        self.c.execute(
            "INSERT INTO estudantes(nome, email, tel, sexo, data_nascimento, endereco, curso, picture) VALUES (?,?,?,?,?,?,?,?)",
            estudante
        )
        self.conn.commit()
        # mostrando mensagem de sucesso
        messagebox.showinfo('Success', f'Student {estudante[0]} registered successfully!')
        
    def view_all_students(self):
        self.c.execute("SELECT * FROM estudantes")
        dados = self.c.fetchall()
        # mostrando todos os estudantes
        
        return dados
        
    def search_student(self, id):
        # buscando aluno pelo ID
        self.c.execute("SELECT * FROM estudantes WHERE id=?", (id,))
        dados = self.c.fetchone()
        
        return dados
        
    def update_student(self, novo_valores):
        # verificando se o número de valores está correto
        if len(novo_valores) != 9:
            messagebox.showerror('Error', 'Update requires 9 values (8 fields + ID at the end).')
            return
        
        # atualizando dados do aluno
        query = "UPDATE estudantes SET nome=?, email=?, tel=?, sexo=?, data_nascimento=?, endereco=?, curso=?, picture=? WHERE id=?"
        self.c.execute(query, novo_valores)
        self.conn.commit()
        # mostrando mensagem de sucesso
        messagebox.showinfo('Success', f'Student with ID:{novo_valores[0]} was updated successfully!')
        0
    def delete_student(self, id):
        # deletando aluno pelo ID
        self.c.execute("DELETE FROM estudantes WHERE id=?", (id,))
        self.conn.commit()
        # mostrando mensagem de sucesso
        messagebox.showinfo('Success', f'Student with ID:{id} was deleted successfully!')
        
# Criando uma instancia do sistema de registro
sistema_de_registro = SistemaDeRegistro()

# Exemplo de registro (8 valores, sem o ID porque ele é automático)
# estudante = ('Lorena', 'lorenadealmeidabrito@gmail.com', '11956874932', 'F', '15/03/2012', 'Brasil,Rio Janeiro', 'Ensino Fundamental', 'imagem.png')
# sistema_de_registro.register_student(estudante)

# Ver estudantes
# sistema_de_registro.view_all_students()

# Procurar aluno pelo ID
# sistema_de_registro.search_student(1)

# Atualizar aluno (9 valores, com ID no final)
# estudante_atualizado = ('Lorena', 'lorenadealmeidabrito@gmail.com', '11956874932', 'F', '15/03/2012', 'USA, Los Angeles', 'Computer Science', 'imagem.png', 1)
# sistema_de_registro.update_student(estudante_atualizado)

# Deletar aluno pelo ID
# sistema_de_registro.delete_student(6)
