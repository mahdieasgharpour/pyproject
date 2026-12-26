#مهدیه اصغرپور
#پروژه فروشگاه آنلاین

import json
from pathlib import Path
from datetime import datetime


class Shop:
    def __init__(self):
        # Each username has its own cart while the program is running.
        self.carts = {}
        self.products_file = Path("products.json")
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

    def get_number(self, message, minimum=1):
        while True:
            try:
                number = int(input(message))
                if number < minimum:
                    print(f"Please enter a number greater than or equal to {minimum}.")
                else:
                    return number
            except ValueError:
                print("Please enter a whole number.")

    def shop_menu(self, username):
        if username not in self.carts:
            self.carts[username] = {}

        while True:
            print("\n" + "=" * 20 + " Shop Menu " + "=" * 20)
            print("1. Show Products")
            print("2. Add to Cart")
            print("3. Show Cart")
            print("4. Remove from Cart")
            print("5. Checkout")
            print("6. Purchase History")
            print("7. Logout")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.show_products()
            elif choice == "2":
                self.add_to_cart(username)
            elif choice == "3":
                self.show_cart(username)
            elif choice == "4":
                self.remove_from_cart(username)
            elif choice == "5":
                self.checkout(username)
            elif choice == "6":
                self.purchase_history(username)
            elif choice == "7":
                print("User logged out.")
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
            stock_text = str(product["quantity"])
            if product["quantity"] == 0:
                stock_text = "Out of Stock"

            print(f"{product['id']}\t{product['name']}\t\t"
                  f"{product['price']}\t\t{stock_text}")

    def add_to_cart(self, username):
        products = self.read_json(self.products_file, [])
        cart = self.carts[username]

        product_id = self.get_number("Enter product ID: ", 1)
        quantity = self.get_number("Enter quantity: ", 1)

        selected_product = None
        for product in products:
            if product["id"] == product_id:
                selected_product = product
                break

        if selected_product is None:
            print("Product not found.")
            return

        current_cart_quantity = cart.get(product_id, 0)
        new_cart_quantity = current_cart_quantity + quantity

        if selected_product["quantity"] == 0:
            print("Out of Stock.")
        elif new_cart_quantity > selected_product["quantity"]:
            print("Not enough stock. Available quantity:",
                  selected_product["quantity"] - current_cart_quantity)
        else:
            cart[product_id] = new_cart_quantity
            print("Product added to cart.")

    def show_cart(self, username):
        cart = self.carts[username]
        products = self.read_json(self.products_file, [])

        print("\n--- Shopping Cart ---")
        if not cart:
            print("Your cart is empty.")
            return

        grand_total = 0

        print("Name\t\tQty\tPrice\t\tTotal")
        for product_id, quantity in cart.items():
            selected_product = None

            for product in products:
                if product["id"] == product_id:
                    selected_product = product
                    break

            if selected_product is not None:
                line_total = selected_product["price"] * quantity
                grand_total += line_total
                print(f"{selected_product['name']}\t\t{quantity}\t"
                      f"{selected_product['price']}\t\t{line_total}")

        print("Cart total:", grand_total)

    def remove_from_cart(self, username):
        cart = self.carts[username]
        product_id = self.get_number("Enter product ID: ", 1)

        if product_id in cart:
            del cart[product_id]
            print("Product removed from cart.")
        else:
            print("This product is not in your cart.")

    def checkout(self, username):
        cart = self.carts[username]

        if not cart:
            print("Your cart is empty. Nothing to checkout.")
            return

        products = self.read_json(self.products_file, [])
        order_products = []
        total_price = 0

        # Check stock again before asking for final confirmation.
        for product_id, quantity in cart.items():
            selected_product = None

            for product in products:
                if product["id"] == product_id:
                    selected_product = product
                    break

            if selected_product is None:
                print("A product in your cart no longer exists.")
                return

            if quantity > selected_product["quantity"]:
                print("Not enough stock for", selected_product["name"])
                return

            item = {
                "product_id": product_id,
                "name": selected_product["name"],
                "quantity": quantity,
                "price": selected_product["price"]
            }
            order_products.append(item)
            total_price += selected_product["price"] * quantity

        print("\n--- Checkout ---")
        print("Total Price:", total_price)
        confirm = input("Confirm purchase? (y/n): ").strip().lower()

        if confirm != "y":
            print("Purchase cancelled.")
            return

        # Reduce stock only after the user confirms the purchase.
        for product_id, quantity in cart.items():
            for product in products:
                if product["id"] == product_id:
                    product["quantity"] -= quantity
                    break

        self.save_json(self.products_file, products)

        orders = self.read_json(self.orders_file, [])
        new_order = {
            "username": username,
            "products": order_products,
            "total": total_price,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        orders.append(new_order)
        self.save_json(self.orders_file, orders)

        self.carts[username] = {}
        print("Purchase completed successfully.")

    def purchase_history(self, username):
        orders = self.read_json(self.orders_file, [])
        found = False

        print("\n--- My Purchase History ---")
        for order in orders:
            if order["username"] == username:
                found = True
                print("\nDate:", order.get("date", "Unknown"))
                for product in order["products"]:
                    line_total = product["price"] * product["quantity"]
                    print("Product:", product["name"])
                    print("Quantity:", product["quantity"])
                    print("Total:", line_total)
                print("Order total:", order["total"])

        if not found:
            print("You have no purchases yet.")
