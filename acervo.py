#esse ainda funciona, só apagar a library.sqlite e executar

import tkinter
from tkinter import messagebox, Toplevel
import sqlite3

# Função para criar/estruturar o banco de dados ao iniciar o aplicativo
def setup_database():
    db = sqlite3.connect('library.sqlite')
    db.execute('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, fullname TEXT, email TEXT UNIQUE, password TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS books(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, publisher TEXT, user_id INTEGER, FOREIGN KEY(user_id) REFERENCES users(id))')
    db.close()
 
# Função para validar o login
def login():
    db = sqlite3.connect('library.sqlite')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE email=? AND password=?", (user_input.get(), pass_input.get()))
    row = cursor.fetchone()
    if row:
        messagebox.showinfo('info', 'Login realizado com sucesso!')
        user_id = row[0]  # ID do usuário logado
        show_library(user_id)
    else:
        messagebox.showinfo('info', 'Email ou senha incorretos.')
    db.close()

# Função para registrar o usuário
def register():
    fullname = fullname_input.get()
    email = email_input.get()
    password = password_input.get()

    if not fullname or not email or not password:
        messagebox.showwarning('Atenção', 'Todos os campos são obrigatórios.')
        return

    db = sqlite3.connect('library.sqlite')
    cursor = db.cursor()
    try:
        cursor.execute("INSERT INTO users(fullname, email, password) VALUES (?, ?, ?)", (fullname, email, password))
        db.commit()
        messagebox.showinfo('Sucesso', 'Cadastro realizado com sucesso!')
        show_login_screen()  # Retorna à tela de login após cadastro
    except sqlite3.IntegrityError:
        messagebox.showerror('Erro', 'Email já cadastrado.')
    finally:
        db.close()

# Função para alternar para a tela de cadastro
def show_register_screen():
    login_frame.pack_forget()
    register_frame.pack(padx=20, pady=20)

# Função para alternar para a tela de login
def show_login_screen():
    register_frame.pack_forget()
    login_frame.pack(padx=20, pady=20)

# Função para exibir o gerenciamento de livros do usuário logado
def show_library(user_id):
    login_frame.pack_forget()
    library_frame.pack(padx=20, pady=20)

    # Atualizar a lista de livros
    update_books_list(user_id)

    # Botão para adicionar um livro
    def add_book_popup():
        popup = Toplevel(main_window)
        popup.title('Adicionar Livro')
        popup.geometry('300x200')

        tkinter.Label(popup, text='Nome do Livro').pack(pady=5)
        title_entry = tkinter.Entry(popup)
        title_entry.pack(pady=5)

        tkinter.Label(popup, text='Editora').pack(pady=5)
        publisher_entry = tkinter.Entry(popup)
        publisher_entry.pack(pady=5)

        def save_book():
            title = title_entry.get()
            publisher = publisher_entry.get()

            if not title or not publisher:
                messagebox.showwarning('Atenção', 'Todos os campos são obrigatórios.')
                return

            db = sqlite3.connect('library.sqlite')
            cursor = db.cursor()
            cursor.execute("INSERT INTO books(title, publisher, user_id) VALUES (?, ?, ?)", (title, publisher, user_id))
            db.commit()
            db.close()
            messagebox.showinfo('Sucesso', 'Livro adicionado com sucesso!')
            popup.destroy()
            update_books_list(user_id)

        tkinter.Button(popup, text='Salvar', command=save_book).pack(pady=10)

    tkinter.Button(library_frame, text='Adicionar Livro', command=add_book_popup).pack(pady=10)

# Atualiza a lista de livros do usuário
def update_books_list(user_id):
    for widget in books_list_frame.winfo_children():
        widget.destroy()

    db = sqlite3.connect('library.sqlite')
    cursor = db.cursor()
    cursor.execute("SELECT id, title, publisher FROM books WHERE user_id=?", (user_id,))
    books = cursor.fetchall()
    db.close()

    for book in books:
        book_id, title, publisher = book
        book_frame = tkinter.Frame(books_list_frame)
        book_frame.pack(fill='x', pady=5)

        tkinter.Label(book_frame, text=f'{title} - {publisher}', anchor='w').pack(side='left', expand=True)

        # Botão de editar
        tkinter.Button(book_frame, text='Editar', command=lambda b_id=book_id: edit_book_popup(b_id, user_id)).pack(side='left', padx=5)

        # Botão de excluir
        tkinter.Button(book_frame, text='Excluir', command=lambda b_id=book_id: delete_book(b_id, user_id)).pack(side='left')

# Função para editar um livro
def edit_book_popup(book_id, user_id):
    popup = Toplevel(main_window)
    popup.title('Editar Livro')
    popup.geometry('300x200')

    db = sqlite3.connect('library.sqlite')
    cursor = db.cursor()
    cursor.execute("SELECT title, publisher FROM books WHERE id=?", (book_id,))
    book = cursor.fetchone()
    db.close()

    tkinter.Label(popup, text='Nome do Livro').pack(pady=5)
    title_entry = tkinter.Entry(popup)
    title_entry.insert(0, book[0])
    title_entry.pack(pady=5)

    tkinter.Label(popup, text='Editora').pack(pady=5)
    publisher_entry = tkinter.Entry(popup)
    publisher_entry.insert(0, book[1])
    publisher_entry.pack(pady=5)

    def save_changes():
        title = title_entry.get()
        publisher = publisher_entry.get()

        if not title or not publisher:
            messagebox.showwarning('Atenção', 'Todos os campos são obrigatórios.')
            return

        db = sqlite3.connect('library.sqlite')
        cursor = db.cursor()
        cursor.execute("UPDATE books SET title=?, publisher=? WHERE id=?", (title, publisher, book_id))
        db.commit()
        db.close()
        messagebox.showinfo('Sucesso', 'Livro atualizado com sucesso!')
        popup.destroy()
        update_books_list(user_id)

    tkinter.Button(popup, text='Salvar', command=save_changes).pack(pady=10)

# Função para excluir um livro
def delete_book(book_id, user_id):
    db = sqlite3.connect('library.sqlite')
    cursor = db.cursor()
    cursor.execute("DELETE FROM books WHERE id=?", (book_id,))
    db.commit()
    db.close()
    messagebox.showinfo('Sucesso', 'Livro excluído com sucesso!')
    update_books_list(user_id)

# Configuração da janela principal
main_window = tkinter.Tk()
main_window.title('Login App')
main_window.geometry('400x300')

# Variáveis de entrada
user_input = tkinter.StringVar()
pass_input = tkinter.StringVar()
fullname_input = tkinter.StringVar()
email_input = tkinter.StringVar()
password_input = tkinter.StringVar()

# Frame de login
login_frame = tkinter.Frame(main_window)
tkinter.Label(login_frame, text='Login Application').grid(row=0, column=0, columnspan=2, pady=20)
tkinter.Label(login_frame, text='Email').grid(row=1, column=0, pady=10)
tkinter.Entry(login_frame, textvariable=user_input).grid(row=1, column=1)
tkinter.Label(login_frame, text='Senha').grid(row=2, column=0, pady=10)
tkinter.Entry(login_frame, textvariable=pass_input, show='*').grid(row=2, column=1)
tkinter.Button(login_frame, text='Login', command=login).grid(row=3, column=0, pady=20)
tkinter.Button(login_frame, text='Cadastrar', command=show_register_screen).grid(row=3, column=1)
login_frame.pack(padx=20, pady=20)

# Frame de cadastro
register_frame = tkinter.Frame(main_window)
tkinter.Label(register_frame, text='Cadastro de Usuário').grid(row=0, column=0, columnspan=2, pady=20)
tkinter.Label(register_frame, text='Nome Completo').grid(row=1, column=0, pady=10)
tkinter.Entry(register_frame, textvariable=fullname_input).grid(row=1, column=1)
tkinter.Label(register_frame, text='Email').grid(row=2, column=0, pady=10)
tkinter.Entry(register_frame, textvariable=email_input).grid(row=2, column=1)
tkinter.Label(register_frame, text='Senha').grid(row=3, column=0, pady=10)
tkinter.Entry(register_frame, textvariable=password_input, show='*').grid(row=3, column=1)
tkinter.Button(register_frame, text='Cadastrar', command=register).grid(row=4, column=0, pady=20)
tkinter.Button(register_frame, text='Voltar para Login', command=show_login_screen).grid(row=4, column=1)

# Frame de gerenciamento de livros
library_frame = tkinter.Frame(main_window)
tkinter.Label(library_frame, text='Minha Biblioteca').pack(pady=20)
books_list_frame = tkinter.Frame(library_frame)
books_list_frame.pack(fill='both', expand=True)

# Inicialização do banco de dados
setup_database()

# Loop principal
main_window.mainloop()
