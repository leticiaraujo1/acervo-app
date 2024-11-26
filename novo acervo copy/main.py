from database import Database
from ui import UI

if __name__ == "__main__":
    db = Database()
    app = UI(db)
    app.main_window.mainloop()
    db.close()
