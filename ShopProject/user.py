#مهدیه اصغرپور 
#پروژه فروشگاه آنلاین

import json
from pathlib import Path


class User:
    def __init__(self):
        self.users_file = Path("users.json")

    def read_users(self):
        try:
            with open(self.users_file, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            with open(self.users_file, "w", encoding="utf-8") as file:
                json.dump([], file, indent=4)
            return []
        except json.JSONDecodeError:
            print("Warning: users.json is empty or damaged.")
            return []

    def save_users(self, users):
        with open(self.users_file, "w", encoding="utf-8") as file:
            json.dump(users, file, ensure_ascii=False, indent=4)

    def signup(self):
        users = self.read_users()

        print("\n--- Sign Up ---")
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        if username == "" or password == "":
            print("Username and password cannot be empty.")
            return

        for user in users:
            if user["username"] == username:
                print("This username already exists.")
                return

        users.append({
            "username": username,
            "password": password
        })

        self.save_users(users)
        print("Registration successful.")

    def login(self):
        users = self.read_users()

        print("\n--- User Login ---")
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        for user in users:
            if user["username"] == username and user["password"] == password:
                print("Login successful. Welcome", username)
                return username

        print("Wrong username or password.")
        return None
