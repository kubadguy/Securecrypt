"""
Example: Basic SkyCrypt usage without a database
"""

import sys
import inspect
sys.path.append("..")
from securecrypt.engines.skycrypt import SkyCrypt
def run_example():
    # Initialize engine
    engine = SkyCrypt(rounds=12)

    # Encrypt password
    password = "superSecret123"
    hashed = engine.crypt(password)
    print(f"Hashed password: {hashed}")

    # Compare correct password
    if engine.compare(password, hashed):
        print("✅ Password match!")
    else:
        print("❌ Password does not match.")

    # Compare wrong password
    if not engine.compare("wrongPass", hashed):
        print("✅ Wrong password rejected.")

def get_code():
    return inspect.getsource(run_example)

if __name__ == "__main__":
    run_example()