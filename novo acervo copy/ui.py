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
        self.borrow_frame = self.create_borrow_frame()

        # Exibe a tela de login ao iniciar o programa
        self.show_login_screen()

    def create_widgets(self):
        # Criar as abas
        self.tab_control = tk.Notebook(self.window)
        
        self.loan_tab = tk.Frame(self.tab_control)
        self.tab_control.add(self.loan_tab, text="Empréstimos")
        self.tab_control.pack(expand=1, fill="both")

        self.create_loan_widgets()

    def create_loan_widgets(self):
        # Label e campo de texto para o nome do tomador
        self.name_label = tk.Label(self.loan_tab, text="Nome do tomador:")
        self.name_label.grid(row=0, column=0, padx=10, pady=10)
        self.name_entry = tk.Entry(self.loan_tab)
        self.name_entry.grid(row=0, column=1, padx=10, pady=10)

        # Label e campo de texto para o email
        self.email_label = tk.Label(self.loan_tab, text="Email do tomador:")
        self.email_label.grid(row=1, column=0, padx=10, pady=10)
        self.email_entry = tk.Entry(self.loan_tab)
        self.email_entry.grid(row=1, column=1, padx=10, pady=10)

        # Label e dropdown para selecionar o livro
        self.book_label = tk.Label(self.loan_tab, text="Selecione o livro:")
        self.book_label.grid(row=2, column=0, padx=10, pady=10)
        self.book_combo = tk.Combobox(self.loan_tab, state="readonly")
        books = self.db.get_all_books()
        self.book_combo['values'] = [book[1] for book in books]  # Apenas os títulos
        self.book_combo.grid(row=2, column=1, padx=10, pady=10)

        # Label e campo de texto para a data de devolução
        self.due_date_label = tk.Label(self.loan_tab, text="Data de devolução:")
        self.due_date_label.grid(row=3, column=0, padx=10, pady=10)
        self.due_date_entry = tk.Entry(self.loan_tab)
        self.due_date_entry.grid(row=3, column=1, padx=10, pady=10)

        # Botão para registrar o empréstimo
        self.add_button = tk.Button(self.loan_tab, text="Registrar Empréstimo", command=self.register_loan)
        self.add_button.grid(row=4, column=0, columnspan=2, pady=20)

        # Listar os empréstimos existentes
        self.loan_list_label = tk.Label(self.loan_tab, text="Empréstimos registrados:")
        self.loan_list_label.grid(row=5, column=0, padx=10, pady=10)
        
        self.loan_listbox = tk.Listbox(self.loan_tab, width=50, height=10)
        self.loan_listbox.grid(row=6, column=0, columnspan=2, padx=10, pady=10)
        self.update_loan_list()
    
    def borrow_book(self, book_title, email, due_date):
        self.db.register_loan(book_title,email, due_date)
    # Obtendo o livro e o usuário correspondentes
        messagebox.showinfo("sucesso", f"Seu livro: {book_title} deverá ser devolvido até {due_date}")
        self.update_borrow_list()



    # Função que cria o painel de login
    def create_login_frame(self):
        frame = tk.Frame(self.main_window, bg="#F6E3D0")
        tk.Label(frame, text="Acervo", font=("Arial", 18), bg="#F6E3D0").pack(pady=20)
        tk.Label(frame, text="Email", bg="#F6E3D0").pack(pady=5)
        tk.Entry(frame, textvariable=self.user_input).pack()  # Campo de entrada para email
        tk.Label(frame, text="Senha", bg="#F6E3D0").pack(pady=5)
       # tk.Entry(frame, textvariable=self.pass_input, show="*").pack()  # Campo de entrada para senha
        password_entry = tk.Entry(frame, textvariable=self.pass_input, show="*")
        password_entry.pack()
        # Botões de login e cadastro
        tk.Button(frame, text="Login", command=self.login, bg="#D0A083", fg="white").pack(pady=10)
        tk.Button(frame, text="Cadastrar", command=self.show_register_screen, bg="#D0A083", fg="white").pack(pady=10)

        frame.bind("<Return>", lambda event: self.login())
        password_entry.bind("<Return>", lambda event: self.login())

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
        tk.Button(
            frame,
            text="Realizar Empréstimo",
            command=self.show_borrow_screen,  # Corrigido para referenciar o método diretamente
            bg="#D0A083",
            fg="white"
        ).pack(pady=10)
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
    
    def create_borrow_frame(self):
        frame = tk.Frame(self.main_window, bg="#F6E3D0")
        tk.Label(frame, text="Empréstimo de Livros", font=("Arial", 18), bg="#F6E3D0").pack(pady=20)

        self.borrow_list_frame = tk.Frame(frame, bg="#F6E3D0")  # Frame para a lista de livros
        self.borrow_list_frame.pack(fill="both", expand=True)

        # Botão para adicionar Empréstimo
        tk.Button(
            frame,
            text="Adicionar Empréstimo",
            command=self.add_borrow_popup,
            bg="#D0A083",
            fg="white"
        ).pack(pady=10)

        # Botão para Voltar
        tk.Button(
            frame,
            text="Voltar",
            command=self.show_home_screen,
            bg="#D0A083",
            fg="white"
        ).pack(pady=10)

        return frame
    
    def update_borrow_list(self):
        loans = self.db.get_all_loans()  # Obtém os livros do usuário
        
        for loan_id, title, name in loans:  # Para cada livro, exibe o título e autor
            book_frame = tk.Frame(self.borrow_list_frame, bg="#F6E3D0")
            book_frame.pack(fill="x", pady=5)
            tk.Label(book_frame, text=f"{title} - {name}", anchor="w", bg="#F6E3D0").pack(side="left", expand=True)
            # Botões de editar e excluir
            tk.Button(book_frame, text="Editar", command=lambda b_id=loan_id: self.edit_book_popup(b_id)).pack(side="left", padx=5)
            tk.Button(book_frame, text="Excluir", command=lambda b_id=loan_id: self.delete_book(b_id)).pack(side="left", padx=5)
        
    def add_borrow_popup(self):
        popup = Toplevel(self.main_window)
        popup.title("Novo empréstimo")
        popup.geometry("300x250")
        popup.configure(bg="#F6E3D0")

        # Selecionar Livro
        tk.Label(popup, text="Selecione o Livro", bg="#F6E3D0").pack(pady=5)
        book_selection = tk.StringVar()
        books = self.db.get_all_books()  # Pega todos os livros da base de dados
        book_titles = [book[1] for book in books]  # Exibe apenas os títulos dos livros

        # Criar o OptionMenu para selecionar o livro
        '''book_dropdown = tk.OptionMenu(popup, book_selection, *book_titles)
        book_dropdown.config(bg="#D0A083", fg="white", highlightthickness=0)
        book_dropdown.pack(pady=5)'''
                
        # Campo para a data de devolução
        tk.Label(popup, text="Data de Devolução (AAAA-MM-DD)", bg="#F6E3D0").pack(pady=5)
        due_date_entry = tk.Entry(popup)
        due_date_entry.pack(pady=5)

        tk.Label(popup, text="Email", bg="#F6E3D0").pack(pady=5)
        email_entry = tk.Entry(popup)
        email_entry.pack(pady=5)

        tk.Button(
            popup,
            text="Confirmar Empréstimo",
            command=lambda: self.borrow_book(book_selection.get(), email_entry.get(),due_date_entry.get()),
            bg="#D0A083",
            fg="white"
        ).pack(pady=10)

        # Botão para Voltar
        tk.Button(
            popup,
            text="Voltar",
            command=self.show_borrow_screen,
            bg="#D0A083",
            fg="white"
        ).pack(pady=10)

    def show_borrow_screen(self):
        self.login_frame.pack_forget()
        self.register_frame.pack_forget()
        self.update_borrow_list()
        self.home_frame.pack_forget()
        self.library_frame.pack_forget()
        self.borrow_frame = self.create_borrow_frame()
        self.borrow_frame.pack(fill="both", expand=True)


    # Funções para alternar entre os frames (telas)
    def show_login_screen(self):
        self.register_frame.pack_forget()  # Oculta o frame de cadastro
        self.home_frame.pack_forget()  # Oculta o frame de home
        self.library_frame.pack_forget()  # Oculta o frame da biblioteca
        self.borrow_frame.pack_forget()
        self.login_frame.pack(fill="both", expand=True)  # Exibe o frame de login

    def show_register_screen(self):
        self.login_frame.pack_forget()  # Oculta o frame de login
        self.register_frame.pack(fill="both", expand=True)  # Exibe o frame de cadastro

    def show_home_screen(self):
        self.library_frame.pack_forget()  # Oculta o frame de biblioteca
        self.login_frame.pack_forget()  # Oculta o frame de login
        self.register_frame.pack_forget()  # Oculta o frame de cadastro
        self.borrow_frame.pack_forget()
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