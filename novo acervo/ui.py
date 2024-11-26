import tkinter as tk
from tkinter import messagebox, Toplevel

# Classe UI representa a interface gráfica do usuário (UI)
class UI:
    # Inicialização da UI com a base de dados
    def __init__(self, db):
        self.db = db  # Referência à base de dados
        self.user_id = None  # ID do usuário, será atribuído após o login
        self.user_fullname = None  # Nome completo do usuário

        # Criação da janela principal
        self.main_window = tk.Tk()
        self.main_window.title("Acervo")  # Título da janela
        self.main_window.geometry("400x500")  # Tamanho da janela
        self.main_window.configure(bg="#F6E3D0")  # Cor de fundo da janela

        # Variáveis de entrada para o login e cadastro
        self.user_input = tk.StringVar()
        self.pass_input = tk.StringVar()
        self.fullname_input = tk.StringVar()
        self.email_input = tk.StringVar()
        self.password_input = tk.StringVar()

        # Frames (painéis) da interface, cada um para uma tela
        self.login_frame = self.create_login_frame()
        self.register_frame = self.create_register_frame()
        self.home_frame = self.create_home_frame()
        self.library_frame = self.create_library_frame()

        # Exibe a tela de login ao iniciar o programa
        self.show_login_screen()

    # Função que cria o painel de login
    def create_login_frame(self):
        frame = tk.Frame(self.main_window, bg="#F6E3D0")
        tk.Label(frame, text="Acervo", font=("Arial", 18), bg="#F6E3D0").pack(pady=20)
        tk.Label(frame, text="Email", bg="#F6E3D0").pack(pady=5)
        tk.Entry(frame, textvariable=self.user_input).pack()  # Campo de entrada para email
        tk.Label(frame, text="Senha", bg="#F6E3D0").pack(pady=5)
        tk.Entry(frame, textvariable=self.pass_input, show="*").pack()  # Campo de entrada para senha
        # Botões de login e cadastro
        tk.Button(frame, text="Login", command=self.login, bg="#D0A083", fg="white").pack(pady=10)
        tk.Button(frame, text="Cadastrar", command=self.show_register_screen, bg="#D0A083", fg="white").pack(pady=10)
        return frame

    # Função que cria o painel de cadastro
    def create_register_frame(self):
        frame = tk.Frame(self.main_window, bg="#F6E3D0")
        tk.Label(frame, text="Cadastro", font=("Arial", 18), bg="#F6E3D0").pack(pady=20)
        tk.Label(frame, text="Nome Completo", bg="#F6E3D0").pack(pady=5)
        tk.Entry(frame, textvariable=self.fullname_input).pack()  # Campo de entrada para nome completo
        tk.Label(frame, text="Email", bg="#F6E3D0").pack(pady=5)
        tk.Entry(frame, textvariable=self.email_input).pack()  # Campo de entrada para email
        tk.Label(frame, text="Senha", bg="#F6E3D0").pack(pady=5)
        tk.Entry(frame, textvariable=self.password_input, show="*").pack()  # Campo de entrada para senha
        # Botões de cadastro e voltar para a tela de login
        tk.Button(frame, text="Cadastrar", command=self.register, bg="#D0A083", fg="white").pack(pady=10)
        tk.Button(frame, text="Voltar", command=self.show_login_screen, bg="#D0A083", fg="white").pack(pady=10)
        return frame

    # Função que cria o painel principal (após login)
    def create_home_frame(self):
        frame = tk.Frame(self.main_window, bg="#F6E3D0")
        self.welcome_label = tk.Label(frame, text="", font=("Arial", 16), bg="#F6E3D0")
        self.welcome_label.pack(pady=20)  # Label para mostrar mensagem de boas-vindas
        # Botões de gerenciamento de biblioteca e logout
        tk.Button(frame, text="Gerenciar Biblioteca", command=self.show_library_screen, bg="#D0A083", fg="white").pack(pady=10)
        tk.Button(frame, text="Sair da Conta", command=self.logout, bg="#D0A083", fg="white").pack(pady=10)
        return frame

    # Função que cria o painel de biblioteca (onde livros são gerenciados)
    def create_library_frame(self):
        frame = tk.Frame(self.main_window, bg="#F6E3D0")
        tk.Label(frame, text="Biblioteca", font=("Arial", 18), bg="#F6E3D0").pack(pady=20)
        self.books_list_frame = tk.Frame(frame, bg="#F6E3D0")  # Frame para a lista de livros
        self.books_list_frame.pack(fill="both", expand=True)
        # Botões para adicionar livros e voltar
        tk.Button(frame, text="Adicionar Livro", command=self.add_book_popup, bg="#D0A083", fg="white").pack(pady=10)
        tk.Button(frame, text="Voltar", command=self.show_home_screen, bg="#D0A083", fg="white").pack(pady=10)
        return frame

    # Funções para alternar entre os frames (telas)
    def show_login_screen(self):
        self.register_frame.pack_forget()  # Oculta o frame de cadastro
        self.home_frame.pack_forget()  # Oculta o frame de home
        self.library_frame.pack_forget()  # Oculta o frame da biblioteca
        self.login_frame.pack(fill="both", expand=True)  # Exibe o frame de login

    def show_register_screen(self):
        self.login_frame.pack_forget()  # Oculta o frame de login
        self.register_frame.pack(fill="both", expand=True)  # Exibe o frame de cadastro

    def show_home_screen(self):
        self.library_frame.pack_forget()  # Oculta o frame de biblioteca
        self.login_frame.pack_forget()  # Oculta o frame de login
        self.register_frame.pack_forget()  # Oculta o frame de cadastro
        self.home_frame.pack(fill="both", expand=True)  # Exibe o frame principal (após login)

    def show_library_screen(self):
        self.home_frame.pack_forget()  # Oculta o frame principal
        self.update_books_list()  # Atualiza a lista de livros
        self.library_frame.pack(fill="both", expand=True)  # Exibe o frame de biblioteca

    # Função de login: valida o email e senha
    def login(self):
        email = self.user_input.get()  # Obtém o email do campo de entrada
        password = self.pass_input.get()  # Obtém a senha do campo de entrada
        user = self.db.validate_login(email, password)  # Valida o login
        if user:
            self.user_id, self.user_fullname = user  # Atribui o id e nome do usuário
            self.welcome_label.config(text=f"Bem-vindo(a), {self.user_fullname}!")  # Exibe a mensagem de boas-vindas
            self.show_home_screen()  # Exibe a tela principal
        else:
            messagebox.showerror("Erro", "Email ou senha incorretos.")  # Mensagem de erro

    # Função de cadastro: cria um novo usuário
    def register(self):
        fullname = self.fullname_input.get()  # Obtém o nome completo
        email = self.email_input.get()  # Obtém o email
        password = self.password_input.get()  # Obtém a senha
        if not self.db.register_user(fullname, email, password):  # Verifica se o email já está cadastrado
            messagebox.showerror("Erro", "Email já cadastrado.")  # Se já estiver, exibe um erro
        else:
            messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso!")  # Sucesso no cadastro
            self.show_login_screen()  # Exibe a tela de login

    # Função para atualizar a lista de livros do usuário
    def update_books_list(self):
        for widget in self.books_list_frame.winfo_children():  # Remove os widgets existentes (se houver)
            widget.destroy()
        books = self.db.get_books_by_user(self.user_id)  # Obtém os livros do usuário
        tk.Label(self.books_list_frame, text=f"Você tem {len(books)} livros cadastrados", font=("Arial", 12), bg="#F6E3D0").pack(pady=10)
        for book_id, title, author in books:  # Para cada livro, exibe o título e autor
            book_frame = tk.Frame(self.books_list_frame, bg="#F6E3D0")
            book_frame.pack(fill="x", pady=5)
            tk.Label(book_frame, text=f"{title} - {author}", anchor="w", bg="#F6E3D0").pack(side="left", expand=True)
            # Botões de editar e excluir
            tk.Button(book_frame, text="Editar", command=lambda b_id=book_id: self.edit_book_popup(b_id)).pack(side="left", padx=5)
            tk.Button(book_frame, text="Excluir", command=lambda b_id=book_id: self.delete_book(b_id)).pack(side="left", padx=5)

    # Função para exibir o pop-up de adicionar livro
    def add_book_popup(self):
        popup = Toplevel(self.main_window)
        popup.title("Adicionar Livro")
        popup.geometry("300x250")
        popup.configure(bg="#F6E3D0")

        tk.Label(popup, text="Título", bg="#F6E3D0").pack(pady=5)
        title = tk.Entry(popup)  # Campo de entrada para o título
        title.pack(pady=5)

        tk.Label(popup, text="Autor", bg="#F6E3D0").pack(pady=5)
        author = tk.Entry(popup)  # Campo de entrada para o autor
        author.pack(pady=5)

        tk.Label(popup, text="Editora", bg="#F6E3D0").pack(pady=5)
        publisher = tk.Entry(popup)  # Campo de entrada para a editora
        publisher.pack(pady=5)

        # Botão de adicionar livro
        tk.Button(popup, text="Adicionar", command=lambda: self.add_book(title.get(), author.get(), publisher.get(), popup), bg="#D0A083", fg="white").pack(pady=10)

    # Função de adicionar livro no banco de dados
    def add_book(self, title, author, publisher, popup):
        if title and author and publisher:  # Verifica se todos os campos foram preenchidos
            self.db.add_book(title, author, publisher, self.user_id)  # Adiciona o livro
            messagebox.showinfo("Sucesso", "Livro adicionado com sucesso!")  # Exibe mensagem de sucesso
            popup.destroy()  # Fecha o pop-up
            self.update_books_list()  # Atualiza a lista de livros
        else:
            messagebox.showerror("Erro", "Todos os campos devem ser preenchidos!")  # Mensagem de erro

    # Função para editar um livro
    def edit_book_popup(self, book_id):
        book = self.db.get_book_by_id(book_id)  # Obtém os dados do livro a ser editado
        if book:
            popup = Toplevel(self.main_window)
            popup.title("Editar Livro")
            popup.geometry("300x250")
            popup.configure(bg="#F6E3D0")

            tk.Label(popup, text="Título", bg="#F6E3D0").pack(pady=5)
            title = tk.Entry(popup)  # Campo de entrada para o título
            title.insert(0, book[0])  # Insere o título atual
            title.pack(pady=5)

            tk.Label(popup, text="Autor", bg="#F6E3D0").pack(pady=5)
            author = tk.Entry(popup)  # Campo de entrada para o autor
            author.insert(0, book[1])  # Insere o autor atual
            author.pack(pady=5)

            tk.Label(popup, text="Editora", bg="#F6E3D0").pack(pady=5)
            publisher = tk.Entry(popup)  # Campo de entrada para a editora
            publisher.insert(0, book[2])  # Insere a editora atual
            publisher.pack(pady=5)

            # Botão para salvar as alterações
            tk.Button(popup, text="Salvar", command=lambda: self.edit_book(book_id, title.get(), author.get(), publisher.get(), popup), bg="#D0A083", fg="white").pack(pady=10)

    # Função para editar o livro no banco de dados
    def edit_book(self, book_id, title, author, publisher, popup):
        if title and author and publisher:  # Verifica se todos os campos foram preenchidos
            self.db.update_book(book_id, title, author, publisher)  # Atualiza os dados do livro
            messagebox.showinfo("Sucesso", "Livro atualizado com sucesso!")  # Mensagem de sucesso
            popup.destroy()  # Fecha o pop-up
            self.update_books_list()  # Atualiza a lista de livros
        else:
            messagebox.showerror("Erro", "Todos os campos devem ser preenchidos!")  # Mensagem de erro

    # Função para excluir um livro
    def delete_book(self, book_id):
        if messagebox.askyesno("Confirmar", "Tem certeza que deseja excluir este livro?"):  # Confirmação antes de excluir
            self.db.delete_book(book_id)  # Exclui o livro
            self.update_books_list()  # Atualiza a lista de livros

    # Função de logout
    def logout(self):
        self.user_id = None  # Limpa o ID do usuário
        self.user_fullname = None  # Limpa o nome do usuário
        self.pass_input.set("")
        self.user_input.set("")
        self.show_login_screen()  # Exibe a tela de login
