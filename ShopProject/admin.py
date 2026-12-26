#مهدیه اصغرپور
#پروژه فروشگاه آنلاین

import json
from pathlib import Path


class Admin:
    def __init__(self):
        self.admin_file = Path("admin.json")
        self.products_file = Path("products.json")
        self.users_file = Path("users.json")
        self.orders_file = Path("orders.json")

    def read_json(self, file_name, default_value):
        try:
            with open(file_name, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            with open(file_name, "w", encoding="utf-8") as file:
                json.dump(default_value, file, ensure_ascii=False, indent=4)
            return default_value
        except json.JSONDecodeError:
            print("Warning: JSON file is empty or damaged.")
            return default_value

    def save_json(self, file_name, data):
        with open(file_name, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def get_number(self, message, minimum=None):
        while True:
            try:
                number = int(input(message))
                if minimum is not None and number < minimum:
                    print("Value is not valid.")
                else:
                    return number
            except ValueError:
                print("Please enter a whole number.")

    def login(self):
        try:
            with open(self.admin_file, "r", encoding="utf-8") as file:
                admin_data = json.load(file)
        except FileNotFoundError:
            print("admin.json was not found. Please create the file first.")
            return False
        except json.JSONDecodeError:
            print("admin.json is empty or damaged.")
            return False

        print("\n--- Admin Login ---")
        username = input("Enter admin username: ").strip()
        password = input("Enter admin password: ").strip()

        if (username == admin_data.get("username") and
                password == admin_data.get("password")):
            print("Admin login successful.")
            return True

        print("Wrong username or password.")
        return False

    def admin_menu(self):
        while True:
            print("\n" + "=" * 20 + " Admin Panel " + "=" * 20)
            print("1. Show Products")
            print("2. Add Product")
            print("3. Delete Product")
            print("4. Update Product")
            print("5. Show Users")
            print("6. Show Purchases")
            print("7. Logout")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.show_products()
            elif choice == "2":
                self.add_product()
            elif choice == "3":
                self.delete_product()
            elif choice == "4":
                self.update_product()
            elif choice == "5":
                self.show_users()
            elif choice == "6":
                self.show_purchases()
            elif choice == "7":
                print("Admin logged out.")
                break
            else:
                print("Invalid choice.")

    def show_products(self):
        products = self.read_json(self.products_file, [])

        print("\nID\tName\t\tPrice\t\tQuantity")
        print("-" * 60)
        if not products:
            print("No products found.")
            return

        for product in products:
            print(f"{product['id']}\t{product['name']}\t\t"
                  f"{product['price']}\t\t{product['quantity']}")

    def add_product(self):
        products = self.read_json(self.products_file, [])

        name = input("Enter product name: ").strip()
        if name == "":
            print("Product name cannot be empty.")
            return

        price = self.get_number("Enter product price: ", 1)
        quantity = self.get_number("Enter product quantity: ", 0)

        # ID is one more than the largest current ID.
        new_id = 1
        for product in products:
            if product["id"] >= new_id:
                new_id = product["id"] + 1

        new_product = {
            "id": new_id,
            "name": name,
            "price": price,
            "quantity": quantity
        }

        products.append(new_product)
        self.save_json(self.products_file, products)
        print("Product added successfully. Product ID:", new_id)

    def delete_product(self):
        products = self.read_json(self.products_file, [])
        product_id = self.get_number("Enter product ID: ", 1)

        new_products = []
        found = False

        for product in products:
            if product["id"] == product_id:
                found = True
            else:
                new_products.append(product)

        if found:
            self.save_json(self.products_file, new_products)
            print("Product deleted successfully.")
        else:
            print("Product not found.")

    def update_product(self):
        products = self.read_json(self.products_file, [])
        product_id = self.get_number("Enter product ID: ", 1)

        selected_product = None
        for product in products:
            if product["id"] == product_id:
                selected_product = product
                break

        if selected_product is None:
            print("Product not found.")
            return

        while True:
            print("\n1. Update Name")
            print("2. Update Price")
            print("3. Update Quantity")
            print("4. Back")
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                new_name = input("Enter new name: ").strip()
                if new_name:
                    selected_product["name"] = new_name
                    self.save_json(self.products_file, products)
                    print("Name updated.")
                else:
                    print("Name cannot be empty.")

            elif choice == "2":
                new_price = self.get_number("Enter new price: ", 1)
                selected_product["price"] = new_price
                self.save_json(self.products_file, products)
                print("Price updated.")

            elif choice == "3":
                new_quantity = self.get_number("Enter new quantity: ", 0)
                selected_product["quantity"] = new_quantity
                self.save_json(self.products_file, products)
                print("Quantity updated.")

            elif choice == "4":
                break
            else:
                print("Invalid choice.")

    def show_users(self):
        users = self.read_json(self.users_file, [])

        print("\n--- Registered Users ---")
        if not users:
            print("No registered users.")
            return

        for number, user in enumerate(users, start=1):
            print(f"{number}. {user['username']}")

    def show_purchases(self):
        orders = self.read_json(self.orders_file, [])

        print("\n--- Purchase History ---")
        if not orders:
            print("No purchases found.")
            return

        for order in orders:
            print("\nUsername:", order["username"])
            if "date" in order:
                print("Date:", order["date"])

            for product in order["products"]:
                line_total = product["price"] * product["quantity"]
                print("Product:", product["name"])
                print("Quantity:", product["quantity"])
                print("Total:", line_total)

            print("Order total:", order["total"])
