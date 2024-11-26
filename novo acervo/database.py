import sqlite3

class Database:
    def __init__(self, db_name="library.sqlite"):
        self.connection = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        with self.connection:
            self.connection.execute('''CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fullname TEXT,
                email TEXT UNIQUE,
                password TEXT
            )''')
            self.connection.execute('''CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                author TEXT,
                publisher TEXT,
                user_id INTEGER,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )''')

    def validate_login(self, email, password):
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, fullname FROM users WHERE email = ? AND password = ?", (email, password))
        return cursor.fetchone()

    def register_user(self, fullname, email, password):
        try:
            with self.connection:
                self.connection.execute("INSERT INTO users (fullname, email, password) VALUES (?, ?, ?)", 
                                        (fullname, email, password))
            return True
        except sqlite3.IntegrityError:
            return False

    def get_books_by_user(self, user_id):
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, title, author FROM books WHERE user_id = ?", (user_id,))
        return cursor.fetchall()

    def add_book(self, title, author, publisher, user_id):
        with self.connection:
            self.connection.execute("INSERT INTO books (title, author, publisher, user_id) VALUES (?, ?, ?, ?)",
                                    (title, author, publisher, user_id))

    def update_book(self, book_id, title, author, publisher):
        with self.connection:
            self.connection.execute("UPDATE books SET title = ?, author = ?, publisher = ? WHERE id = ?", 
                                    (title, author, publisher, book_id))

    def delete_book(self, book_id):
        with self.connection:
            self.connection.execute("DELETE FROM books WHERE id = ?", (book_id,))

    def get_book_by_id(self, book_id):
        cursor = self.connection.cursor()
        cursor.execute("SELECT title, author, publisher FROM books WHERE id = ?", (book_id,))
        return cursor.fetchone()

    def close(self):
        self.connection.close()
