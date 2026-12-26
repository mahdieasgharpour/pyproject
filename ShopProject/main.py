#مهدیعه اصغرپور
#پروژه فروشگاه آنلاین

from admin import Admin
from user import User
from shop import Shop


def main():
    admin = Admin()
    user_system = User()
    shop = Shop()

    while True:
        print("\n" + "=" * 24 + " Online Shop " + "=" * 24)
        print("1. Admin")
        print("2. User")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            if admin.login():
                admin.admin_menu()

        elif choice == "2":
            while True:
                print("\n" + "=" * 20 + " User Menu " + "=" * 20)
                print("1. Login")
                print("2. Sign Up")
                print("3. Back")

                user_choice = input("Enter your choice: ").strip()

                if user_choice == "1":
                    username = user_system.login()
                    if username:
                        shop.shop_menu(username)

                elif user_choice == "2":
                    user_system.signup()

                elif user_choice == "3":
                    break

                else:
                    print("Invalid choice. Please try again.")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2 or 0.")


if __name__ == "__main__":
    main()
