

from storage import load_data, save_data
from utlis import get_menu_choice, get_nonempty_input


def user_menu(username):
    """
    Display user dashboard and handle user actions.
    """
    while True:
        print("\n1. Request Book")
        print("2. Return Book")
        print("3. Logout")

        ch = get_menu_choice(3)

        if ch == 1:
            request_book(username)
        elif ch == 2:
            return_book(username)
        else:
            break


def request_book(username):
    """
    Allow user to request a book if available.
    """
    data = load_data()

    print("\nAvailable books:")
    for book_id, info in data["books"].items():
        print(f"{book_id} - Available: {info['available']}")

    book_id = get_nonempty_input("Enter Book ID: ").upper()

    if book_id not in data["books"]:
        print("Book not found")
        return

    if data["books"][book_id]["available"] == 0:
        print("No copies available")
        return

    issue_id = str(len(data["issues"]) + 1)

    data["issues"][issue_id] = {
        "user": username,
        "book": book_id,
        "status": "PENDING"
    }

    save_data(data)
    print("Request sent. Waiting for admin approval.")


def return_book(username):
    """
    Allow user to return approved book.
    """
    data = load_data()
    issue_id = get_nonempty_input("Issue ID: ")

    if issue_id not in data["issues"]:
        print("Invalid Issue ID")
        return

    issue = data["issues"][issue_id]

    if issue["user"] != username:
        print("You cannot return someone else's book")
        return

    if issue["status"] != "APPROVED":
        print("Book not approved yet")
        return

    book_id = issue["book"]
    data["books"][book_id]["available"] += 1
    issue["status"] = "RETURNED"

    save_data(data)

    print("Book returned successfully")
    print("Remaining copies:", data["books"][book_id]["available"])
