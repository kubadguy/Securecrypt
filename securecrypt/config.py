# securecrypt/config.py
"""
Configuration & constants for SecureCrypt.
"""

import os

# Default engine
DEFAULT_ENGINE = "skycrypt"

# Path to routes file
ROUTES_FILE = os.path.join(os.getcwd(), ".securecrypt.allroutes")

# Supported engines
ENGINES = {
    "skycrypt": "securecrypt.engines.skycrypt",
    "hashcrypt": "securecrypt.engines.hashcrypt",
    "custom": "securecrypt.engines.custom_engine",
}

# Default database path
DATABASE_PATH = os.path.join(os.getcwd(), "securecrypt_db.sqlite3")

# Git temporary clone path
GIT_CLONE_PATH = os.path.join(os.getcwd(), "securecrypt_git")

# Other constants
VERSION = "1.0.0"
AUTHOR = "Kushaal Srinanadan Reddy B"
