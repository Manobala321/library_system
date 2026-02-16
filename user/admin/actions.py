# admin/actions.py

from storage import load_data, save_data
from utlis import get_menu_choice, get_nonempty_input


def admin_menu():
    """
    Display admin dashboard and handle admin operations.
    """
    while True:
        print("\n1. View Requests")
        print("2. Approve Request")
        print("3. Delete Request")
        print("4. Logout")

        ch = get_menu_choice(4)

        if ch == 1:
            view_requests()
        elif ch == 2:
            approve_request()
        elif ch == 3:
            delete_request()
        else:
            break


def view_requests():
    """
    Show all issue requests.
    """
    data = load_data()

    if not data["issues"]:
        print("No requests")
        return

    for issue_id, issue in data["issues"].items():
        print("Issue ID:", issue_id, issue)


def approve_request():
    """
    Approve a pending book request.
    """
    data = load_data()
    issue_id = get_nonempty_input("Issue ID: ")

    if issue_id not in data["issues"]:
        print("Invalid Issue ID")
        return

    issue = data["issues"][issue_id]
    book_id = issue["book"]

    if data["books"][book_id]["available"] == 0:
        print("No copies left")
        return

    issue["status"] = "APPROVED"
    data["books"][book_id]["available"] -= 1

    save_data(data)

    print("Request approved")
    print("Remaining copies:", data["books"][book_id]["available"])


def delete_request():
    """
    Remove a request from the system.
    """
    data = load_data()
    issue_id = get_nonempty_input("Issue ID to delete: ")

    if issue_id not in data["issues"]:
        print("Invalid Issue ID")
        return

    del data["issues"][issue_id]

    save_data(data)
    print("Request deleted")
