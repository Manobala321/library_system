
from utlis import get_menu_choice
from user.auth import user_register, user_login
from admin.auth import admin_register, admin_login

def main():
    """
    Application entry point.
    Handles top-level navigation only.
    """
    while True:
        print("\n=== LIBRARY MANAGEMENT SYSTEM ===")
        print("1. User Register")
        print("2. User Login")
        print("3. Admin Register")
        print("4. Admin Login")
        print("5. Exit")

        ch = get_menu_choice(5)

        if ch == 1:
            user_register()
        elif ch == 2:
            user_login()
        elif ch == 3:
            admin_register()
        elif ch == 4:
            admin_login()
        else:
            print("Thank you")
            break


if __name__ == "__main__":
    main()
