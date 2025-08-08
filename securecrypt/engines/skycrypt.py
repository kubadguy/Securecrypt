"""
SkyCrypt Engine
A bcrypt-based encryption/decryption interface.
"""

import bcrypt
import os

class SkyCrypt:
    def __init__(self, rounds: int = 12):
        self.rounds = rounds

    def crypt(self, text: str) -> str:
        """
        Encrypt the text using bcrypt and return a UTF-8 string.
        Suitable for storing in a database.
        """
        salt = bcrypt.gensalt(rounds=self.rounds)
        hashed = bcrypt.hashpw(text.encode("utf-8"), salt)
        return hashed.decode("utf-8")  # Store as string

    def compare(self, text: str, hashed: str) -> bool:
        """
        Compare plain text with hashed value.
        Accepts stored hash as UTF-8 string from DB.
        """
        if isinstance(hashed, str):
            hashed = hashed.encode("utf-8")
        return bcrypt.checkpw(text.encode("utf-8"), hashed)

    def secure_compare(self, text: str, hashed: str) -> bool:
        """
        Extra layer: bcrypt inherently handles salt comparison,
        but this method exists for API symmetry.
        """
        return self.compare(text, hashed)

    def generate_salt(self) -> str:
        """
        Generate a fresh salt and return as UTF-8 string.
        """
        return bcrypt.gensalt(rounds=self.rounds).decode("utf-8")
