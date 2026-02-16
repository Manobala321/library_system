

def get_nonempty_input(msg):
    """Ensure user does not enter empty input."""
    while True:
        val = input(msg).strip()
        if val:
            return val
        print("Input cannot be empty")
