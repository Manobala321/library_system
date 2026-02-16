# storage.py
import json
import os
from config import DATA_FILE

def load_data():
    """
    Load application data from JSON file.
    If file does not exist or is corrupted, initialize with default structure.

    Returns:
        dict: Complete system data (users, admins, books, issues)
    """
    default_data = {
        "users": {},
        "admins": {},
        "books": {
            "B1": {"available": 5},
            "B2": {"available": 3},
            "B3": {"available": 2}
        },
        "issues": {}
    }

    if not os.path.exists(DATA_FILE):
        save_data(default_data)
        return default_data

    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except Exception:
        save_data(default_data)
        return default_data


def save_data(data):
    """
    Persist current system state into JSON file.

    Parameters:
        data (dict): Updated system data
    """
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)
