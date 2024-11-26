import tkinter
from tkinter import messagebox, Toplevel
import sqlite3

## Funções 

# Criar/estruturar o banco de dados ao iniciar o aplicativo
def setup_database():
    db = sqlite3.connect('library.sqlite')
    db.execute('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, fullname TEXT, email TEXT UNIQUE, password TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS books(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, author TEXT, publisher TEXT, user_id INTEGER, FOREIGN KEY(user_id) REFERENCES users(id))')
    db.close()

# Validar o login
def login():
    db = sqlite3.connect('library.sqlite')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE email=? AND password=?", (user_input.get(), pass_input.get()))
    row = cursor.fetchone()
    db.close()
    if row:
        user_id = row[0]  # ID do usuário logado
        fullname = row[1]  # Nome do usuário logado
        show_library(user_id, fullname)
    else:
        messagebox.showinfo('Erro', 'Email ou senha incorretos.')

# Registrar o usuário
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
        messagebox.showinfo('Sucesso', 'Cadastro realizado com sucesso! Bem-vindo, ' + fullname + '!')
        show_login_screen()
    except sqlite3.IntegrityError:
        messagebox.showerror('Erro', 'Email já cadastrado.')
    finally:
        db.close()

# Alternar para a tela de cadastro
def show_register_screen():
    login_frame.pack_forget()
    register_frame.pack(padx=20, pady=20)

# Alternar para a tela de login
def show_login_screen():
    register_frame.pack_forget()
    login_frame.pack(padx=20, pady=20)

# Exibir a biblioteca do usuário logado
def show_library(user_id, fullname):
    login_frame.pack_forget()
    library_frame.pack(padx=20, pady=20)

    welcome_label.config(text=f'Bem-vindo(a), {fullname}!')
    update_books_list(user_id)

    # Adicionar livros
    def add_book_popup():
        popup = Toplevel(main_window)
        popup.title('Adicionar Livro')
        popup.geometry('300x250')
        popup.configure(bg='#F6E3D0')

        tkinter.Label(popup, text='Nome do Livro', bg='#F6E3D0').pack(pady=5)
        title_entry = tkinter.Entry(popup)
        title_entry.pack(pady=5)

        tkinter.Label(popup, text='Autor', bg='#F6E3D0').pack(pady=5)
        author_entry = tkinter.Entry(popup)
        author_entry.pack(pady=5)

        tkinter.Label(popup, text='Editora', bg='#F6E3D0').pack(pady=5)
        publisher_entry = tkinter.Entry(popup)
        publisher_entry.pack(pady=5)

        # Salvar livro
        def save_book():
            title = title_entry.get()
            author = author_entry.get()
            publisher = publisher_entry.get()

            if not title or not author or not publisher:
                messagebox.showwarning('Atenção', 'Todos os campos são obrigatórios.')
                return

            db = sqlite3.connect('library.sqlite')
            cursor = db.cursor()
            cursor.execute("INSERT INTO books(title, author, publisher, user_id) VALUES (?, ?, ?, ?)", (title, author, publisher, user_id))
            db.commit()
            db.close()
            messagebox.showinfo('Sucesso', 'Livro adicionado com sucesso!')
            popup.destroy()
            update_books_list(user_id)

        tkinter.Button(popup, text='Salvar', command=save_book, bg='#D0A083', fg='white').pack(pady=10)
    tkinter.Button(library_frame, text='Adicionar Livro', command=add_book_popup, bg='#D0A083', fg='white').pack(pady=10)
    tkinter.Button(library_frame, text='Sair da conta', command=logout, bg='#D0A083', fg='white').pack(pady=10)


# Logout
def logout():
    library_frame.pack_forget()
    user_input.set("")
    pass_input.set("")
    show_login_screen()
    messagebox.showinfo('Logout', 'Você saiu da sua conta.')

# Atualiza a lista de livros do usuário
def update_books_list(user_id):
    for widget in books_list_frame.winfo_children():
        widget.destroy()

    db = sqlite3.connect('library.sqlite')
    cursor = db.cursor()
    cursor.execute("SELECT id, title, author FROM books WHERE user_id=?", (user_id,))
    books = cursor.fetchall()
    db.close()

    book_count_label.config(text=f"Livros cadastrados: {len(books)}")

    for book in books:
        book_id, title, author = book
        book_frame = tkinter.Frame(books_list_frame, bg='#F6E3D0')
        book_frame.pack(fill='x', pady=5)

        tkinter.Label(book_frame, text=f'{title} - {author}', anchor='w', bg='#F6E3D0').pack(side='left', expand=True)

        tkinter.Button(book_frame, text='Editar', command=lambda b_id=book_id: edit_book_popup(b_id, user_id), bg='#D0A083', fg='white').pack(side='left', padx=5)
        tkinter.Button(book_frame, text='Excluir', command=lambda b_id=book_id: delete_book(b_id, user_id), bg='#D0A083', fg='white').pack(side='left')

# Editar um livro
def edit_book_popup(book_id, user_id):
    popup = Toplevel(main_window)
    popup.title('Editar Livro')
    popup.geometry('300x250')
    popup.configure(bg='#F6E3D0')

    db = sqlite3.connect('library.sqlite')
    cursor = db.cursor()
    cursor.execute("SELECT title, author, publisher FROM books WHERE id=?", (book_id,))
    book = cursor.fetchone()
    db.close()

    tkinter.Label(popup, text='Nome do Livro', bg='#F6E3D0').pack(pady=5)
    title_entry = tkinter.Entry(popup)
    title_entry.insert(0, book[0])
    title_entry.pack(pady=5)

    tkinter.Label(popup, text='Autor', bg='#F6E3D0').pack(pady=5)
    author_entry = tkinter.Entry(popup)
    author_entry.insert(0, book[1])
    author_entry.pack(pady=5)

    tkinter.Label(popup, text='Editora', bg='#F6E3D0').pack(pady=5)
    publisher_entry = tkinter.Entry(popup)
    publisher_entry.insert(0, book[2])
    publisher_entry.pack(pady=5)

    def save_changes():
        title = title_entry.get()
        author = author_entry.get()
        publisher = publisher_entry.get()

        if not title or not author or not publisher:
            messagebox.showwarning('Atenção', 'Todos os campos são obrigatórios.')
            return

        db = sqlite3.connect('library.sqlite')
        cursor = db.cursor()
        cursor.execute("UPDATE books SET title=?, author=?, publisher=? WHERE id=?", (title, author, publisher, book_id))
        db.commit()
        db.close()
        messagebox.showinfo('Sucesso', 'Livro atualizado com sucesso!')
        popup.destroy()
        update_books_list(user_id)

    tkinter.Button(popup, text='Salvar', command=save_changes, bg='#D0A083', fg='white').pack(pady=10)

# Excluir um livro
def delete_book(book_id, user_id):
    db = sqlite3.connect('library.sqlite')
    cursor = db.cursor()
    cursor.execute("DELETE FROM books WHERE id=?", (book_id,))
    db.commit()
    db.close()
    messagebox.showinfo('Sucesso', 'Livro excluído com sucesso!')
    update_books_list(user_id)


## Configurações de janelas e variáveis

# Configuração da janela principal
main_window = tkinter.Tk()
main_window.title('Acervo')
main_window.geometry('400x500')
main_window.configure(bg='#F6E3D0')

# Variáveis de entrada
user_input = tkinter.StringVar()
pass_input = tkinter.StringVar()
fullname_input = tkinter.StringVar()
email_input = tkinter.StringVar()
password_input = tkinter.StringVar()

# Frame de login
login_frame = tkinter.Frame(main_window, bg='#F6E3D0')
tkinter.Label(login_frame, text='Acervo', font=('Arial', 18), bg='#F6E3D0').grid(row=0, column=0, columnspan=2, pady=20)
tkinter.Label(login_frame, text='Email', bg='#F6E3D0').grid(row=1, column=0, pady=10)
tkinter.Entry(login_frame, textvariable=user_input).grid(row=1, column=1)
tkinter.Label(login_frame, text='Senha', bg='#F6E3D0').grid(row=2, column=0, pady=10)
tkinter.Entry(login_frame, textvariable=pass_input, show='*').grid(row=2, column=1)
tkinter.Button(login_frame, text='Login', command=login, bg='#D0A083', fg='white').grid(row=3, column=0, pady=20)
tkinter.Button(login_frame, text='Cadastrar', command=show_register_screen, bg='#D0A083', fg='white').grid(row=3, column=1)
login_frame.pack(padx=20, pady=20)

# Frame de cadastro
register_frame = tkinter.Frame(main_window, bg='#F6E3D0')
tkinter.Label(register_frame, text='Bem-vindo ao Acervo!', font=('Arial', 14), bg='#F6E3D0').pack(pady=20)
tkinter.Label(register_frame, text='Nome Completo', bg='#F6E3D0').pack(pady=5)
tkinter.Entry(register_frame, textvariable=fullname_input).pack()
tkinter.Label(register_frame, text='Email', bg='#F6E3D0').pack(pady=5)
tkinter.Entry(register_frame, textvariable=email_input).pack()
tkinter.Label(register_frame, text='Senha', bg='#F6E3D0').pack(pady=5)
tkinter.Entry(register_frame, textvariable=password_input, show='*').pack()
tkinter.Button(register_frame, text='Cadastrar', command=register, bg='#D0A083', fg='white').pack(pady=20)
tkinter.Button(register_frame, text='Voltar ao Login', command=show_login_screen, bg='#D0A083', fg='white').pack()

# Frame da biblioteca
library_frame = tkinter.Frame(main_window, bg='#F6E3D0')
welcome_label = tkinter.Label(library_frame, text='', font=('Arial', 16), bg='#F6E3D0')
welcome_label.pack(pady=20)
book_count_label = tkinter.Label(library_frame, text='', bg='#F6E3D0')
book_count_label.pack(pady=10)
books_list_frame = tkinter.Frame(library_frame, bg='#F6E3D0')
books_list_frame.pack(fill='both', expand=True)

# Inicialização do banco de dados
setup_database()

# Loop principal
main_window.mainloop()
