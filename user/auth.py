
from storage import load_data, save_data
from utlis import get_nonempty_input, get_gender, get_age, get_email
from user.actions import user_menu

def user_register():
    """Register a new library user."""
    data = load_data()
    username = get_nonempty_input("Username: ")

    if username in data["users"]:
        print("User already exists")
        return

    password = get_nonempty_input("Password: ")
    gender = get_gender()
    age = get_age()
    email = get_email()

    data["users"][username] = {
        "password": password,
        "gender": gender,
        "age": age,
        "email": email
    }

    save_data(data)
    print("User registered successfully")
