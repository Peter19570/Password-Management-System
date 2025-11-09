# PROJECT THREE - PASSWORD MANAGEMENT SYSTEM (GUI VERSION WITH TKINTER)

from tkinter import *
import sqlite3 as sq


class Database:
    def __init__(self, db_name="pw_man.db"):
        self.db_name = db_name
        self.create_tb()

    def create_tb(self):
        with sq.connect(self.db_name) as db:
            db_cur = db.cursor()
            db_cur.execute(
                "CREATE TABLE IF NOT EXISTS app_password_tb("
                "app_password_id INTEGER PRIMARY KEY,"
                "app_name VARCHAR(100) NOT NULL,"
                "password TEXT NOT NULL)"
            )
            db.commit()

    def add_db(self, app_name, password):
        with sq.connect(self.db_name) as db:
            db_cur = db.cursor()
            db_cur.execute(
                "INSERT INTO app_password_tb(app_name, password)" "VALUES(?, ?)",
                (
                    app_name,
                    password,
                ),
            )
            db.commit()

    def get_all_db(self):
        with sq.connect(self.db_name) as db:
            db_cur = db.cursor()
            db_cur.execute("SELECT * FROM app_password_tb")
        return db_cur.fetchall()

    def search_db(self, app_name):
        with sq.connect(self.db_name) as db:
            db_cur = db.cursor()
            db_cur.execute(
                "SELECT * FROM app_password_tb WHERE app_name = ?", (app_name,)
            )
        return db_cur.fetchall()


class AppPasswordModel:
    def __init__(self, app_name="", password=""):
        self.app_name = app_name
        self.password = password


class AppPasswordManager:
    def __init__(self):
        self.app_password_db = Database()

    def add_data(self, app_name, password):
        data = AppPasswordModel(app_name, password)
        self.app_password_db.add_db(data.app_name, data.password)

    def show_all(self, window):
        for app_password in self.app_password_db.get_all_db():
            show_screen = (
                f"App Name: {app_password[1]} \nPassword: {app_password[2]} \n"
            )
            Label(
                window,
                text=show_screen,
                font=("Segoe UI", 10),
                bg="#34495e",
                fg="#ecf0f1",
                relief="flat",
                padx=15,
                pady=10,
                anchor="w",
            ).grid(sticky="ew", padx=10, pady=5)

            Button(
                window,
                text="Copy Password",
                command=lambda pw=app_password[2]: self.copy_password(pw, window),
                font=("Segoe UI", 9, "bold"),
                bg="#9b59b6",
                fg="white",
                activebackground="#8e44ad",
                activeforeground="white",
                relief="flat",
                bd=0,
                padx=15,
                pady=8,
                cursor="hand2",
            ).grid(padx=10, pady=5)

    def search_data(self, app_name, window):
        for app_password in self.app_password_db.search_db(app_name):
            show_screen = (
                f"App Name: {app_password[1]} \nPassword: {app_password[2]} \n"
            )
            Label(
                window,
                text=show_screen,
                bg="#f0f4f8",
                fg="#2d3748",
                font=("Segoe UI", 10),
                justify="left",
                anchor="w",
            ).grid(sticky="w", padx=20, pady=(10, 5))

            Button(
                window,
                text="Copy Password",
                command=lambda pw=app_password[2]: self.copy_password(pw, window),
                bg="#48bb78",
                fg="white",
                font=("Segoe UI", 9, "bold"),
                relief="flat",
                borderwidth=0,
                cursor="hand2",
                activebackground="#38a169",
                activeforeground="white",
            ).grid(sticky="ew", padx=20, pady=(5, 10), ipady=6)

    def copy_password(self, password, window):
        window.clipboard_clear()
        window.clipboard_append(password)
        window.update()


class AppPasswordUI:
    def __init__(self):
        self.app_manager = AppPasswordManager()

    def render(self, window):
        self.window = window
        self.window.title("Password Manager App")
        # text labels
        window.config(bg="#2c3e50")
        app_name_label = Label(
            window,
            text="App Name",
            font=("Segoe UI", 10, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1",
            padx=10,
            pady=5,
        )
        app_name_label.grid(row=0, column=0, sticky="w", padx=10, pady=10)

        password_label = Label(
            window,
            text="Password",
            font=("Segoe UI", 10, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1",
            padx=10,
            pady=5,
        )
        password_label.grid(row=1, column=0, sticky="w", padx=10, pady=10)

        search_label = Label(
            window,
            text="Search App",
            font=("Segoe UI", 10, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1",
            padx=10,
            pady=5,
        )
        search_label.grid(row=3, column=0, sticky="w", padx=10, pady=10)

        # text input boxes
        app_name_input = Entry(
            window,
            font=("Segoe UI", 10),
            bg="#34495e",
            fg="#ecf0f1",
            insertbackground="#ecf0f1",
            relief="flat",
            bd=2,
            highlightthickness=2,
            highlightbackground="#7f8c8d",
            highlightcolor="#3498db",
        )
        app_name_input.grid(row=0, column=1, padx=10, pady=10, ipady=5)

        password_input = Entry(
            window,
            font=("Segoe UI", 10),
            bg="#34495e",
            fg="#ecf0f1",
            insertbackground="#ecf0f1",
            relief="flat",
            bd=2,
            highlightthickness=2,
            highlightbackground="#7f8c8d",
            highlightcolor="#3498db",
        )
        password_input.grid(row=1, column=1, padx=10, pady=10, ipady=5)

        search_input = Entry(
            window,
            font=("Segoe UI", 10),
            bg="#34495e",
            fg="#ecf0f1",
            insertbackground="#ecf0f1",
            relief="flat",
            bd=2,
            highlightthickness=2,
            highlightbackground="#7f8c8d",
            highlightcolor="#3498db",
        )
        search_input.grid(row=3, column=1, padx=10, pady=10, ipady=5)

        # buttons
        add_password_btn = Button(
            window,
            text="Save Details",
            command=lambda: self.app_manager.add_data(
                app_name_input.get(), password_input.get()
            ),
            font=("Segoe UI", 10, "bold"),
            bg="#27ae60",
            fg="white",
            activebackground="#229954",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=20,
            pady=10,
            cursor="hand2",
        )
        add_password_btn.grid(
            row=2, column=0, columnspan=2, pady=15, padx=10, sticky="ew"
        )

        show_all_btn = Button(
            window,
            text="Show All",
            command=lambda: self.app_manager.show_all(self.window),
            font=("Segoe UI", 10, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=20,
            pady=10,
            cursor="hand2",
        )
        show_all_btn.grid(row=4, column=0, columnspan=2, pady=5, padx=10, sticky="ew")

        search_btn = Button(
            window,
            text="Search",
            command=lambda: self.app_manager.search_data(
                search_input.get(), self.window
            ),
            font=("Segoe UI", 10, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=20,
            pady=10,
            cursor="hand2",
        )
        search_btn.grid(row=5, column=0, columnspan=2, pady=5, padx=10, sticky="ew")


def main():
    window = Tk()
    user = AppPasswordUI()
    user.render(window)
    window.mainloop()


if __name__ == "__main__":
    main()

