# admin/auth.py

from storage import load_data, save_data
from utlis import get_nonempty_input
from admin.actions import admin_menu


def admin_register():
    """
    Register a new admin.
    """
    data = load_data()
    username = get_nonempty_input("Admin username: ")

    if username in data["admins"]:
        print("Admin already exists")
        return

    password = get_nonempty_input("Password: ")

    data["admins"][username] = {
        "password": password
    }

    save_data(data)
    print("Admin registered successfully")


def admin_login():
    """
    Authenticate admin credentials.
    """
    data = load_data()
    username = get_nonempty_input("Admin username: ")
    password = get_nonempty_input("Password: ")

    if (
        username in data["admins"]
        and data["admins"][username]["password"] == password
    ):
        print("Admin login successful")
        admin_menu()
    else:
        print("Invalid credentials")
