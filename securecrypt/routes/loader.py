# routes/loader.py
import os

ROUTES_FILE = ".securecrypt.allroutes"

def load_routes():
    """
    Loads the content of the `.securecrypt.allroutes` file.
    Returns:
        str: File contents as a string.
    """
    if not os.path.exists(ROUTES_FILE):
        raise FileNotFoundError(f"Routes file '{ROUTES_FILE}' not found.")
    
    with open(ROUTES_FILE, "r", encoding="utf-8") as f:
        return f.read()
