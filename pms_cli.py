# PROJECT THREE - PASSWORD MANAGEMENT SYSTEM (CLI VERSION)

from cryptography.fernet import Fernet
from dotenv import load_dotenv
import sqlite3 as sq
import os

load_dotenv()
key = os.getenv("FERNET_KEY")
cipher = Fernet(key.encode())


class Database:
    def __init__(self, db_name="password_manager.db"):
        self.db_name = db_name
        self.create_tb()

    # create database / tables
    def create_tb(self):
        with sq.connect(self.db_name) as db:
            db_cur = db.cursor()
            db_cur.execute(
                "CREATE TABLE IF NOT EXISTS app_password_tb("
                "id INTEGER PRIMARY KEY,"
                "app_name VARCHAR(100) NOT NULL,"
                "app_password TEXT NOT NULL)"
            )
            db.commit()

    # insert into table
    def insert_tb(self, app_name, app_password):
        with sq.connect(self.db_name) as db:
            db_cur = db.cursor()
            db_cur.execute(
                "INSERT INTO app_password_tb(app_name, app_password)" "VALUES(?, ?)",
                (
                    app_name,
                    app_password,
                ),
            )
            db.commit()

    # select from the tables
    def get_all(self):
        with sq.connect(self.db_name) as db:
            db_cur = db.cursor()
            db_cur.execute("SELECT * FROM app_password_tb")
        return db_cur.fetchall()


# model for taking a single user input
class AppPasswordModel:
    def __init__(self, app_name="", password=""):
        self.app_name = app_name
        self.password = password


class PasswordEncryption:
    def __init__(self):
        pass

    def encryption(self, password):
        encrypted = cipher.encrypt(password.encode())
        return encrypted

    def decryption(self, encrypted_password):
        decrypted = cipher.decrypt(encrypted_password)
        return decrypted


class AppPasswordManager:
    def __init__(self):
        self.db = Database()
        self.encrypt_decrypt = PasswordEncryption()

    # create user input
    def take_info(self):
        app_name = input("Enter App Name: ")
        app_password = input("Enter App Password: ")
        encrypted_password = self.encrypt_decrypt.encryption(app_password)
        user_info = AppPasswordModel(app_name, encrypted_password)
        self.db.insert_tb(user_info.app_name, user_info.password)
        print("Information Saved ! \n")

    # show all app and password that have been saved in the database
    def view_data(self):
        for user_info in self.db.get_all():
            print(
                f"App Name: {user_info[1]} \nPassword: {self.encrypt_decrypt.decryption(user_info[2]).decode()} \n"
            )

    # helper method for receiving user command to perform required task
    def menu(self):
        while True:
            user_cmd = (
                input(
                    "(A)Save App & Password (B)View All Apps & Passwords (C)Exit Program: "
                )
                .strip()
                .upper()
            )
            if user_cmd == "A":
                self.take_info()
            elif user_cmd == "B":
                self.view_data()
            elif user_cmd == "C":
                print("Program Closed ! \n")
                break
            else:
                print("Not Available in Options \n")


def main():
    user_1 = AppPasswordManager()
    user_1.menu()


if __name__ == "__main__":
    main()
