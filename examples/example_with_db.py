"""
Example: Using SkyCrypt with MemoryDB
(Replace with MySQLDB, PostgresDB, SQLiteDB for production)
"""

import sys
import inspect
sys.path.append("..")
from securecrypt.engines.skycrypt import SkyCrypt
from securecrypt.database.memory_db import MemoryDB

def run_example():
    # Initialize
    engine = SkyCrypt(rounds=12)
    db = MemoryDB()

    # Register a user
    username = "alice"
    password = "myStrongPass"
    hashed = engine.crypt(password)
    db.insert_user(username, hashed)
    print(f"User '{username}' registered.")

    # Login attempt
    input_password = "myStrongPass"
    user = db.get_user(username)

    if user and engine.compare(input_password, user["password_hash"]):
        print("✅ Login successful.")
    else:
        print("❌ Login failed.")

    # Another login with wrong password
    if not engine.compare("wrong123", user["password_hash"]):
        print("✅ Wrong password blocked.")

def get_code():
    return inspect.getsource(run_example)

if __name__ == "__main__":
    run_example()