"""
HashCrypt Engine
A SHA-256 + salt based hashing system.
"""

import hashlib
import os
import hmac

class HashCrypt:
    def __init__(self, salt_length: int = 16):
        self.salt_length = salt_length

    def crypt(self, text: str) -> str:
        """Create a salted SHA-256 hash."""
        salt = os.urandom(self.salt_length)
        hash_obj = hashlib.sha256(salt + text.encode()).hexdigest()
        return f"{salt.hex()}${hash_obj}"

    def compare(self, text: str, hashed: str) -> bool:
        """Compare salted hash with provided text."""
        salt_hex, hash_val = hashed.split("$")
        salt = bytes.fromhex(salt_hex)
        new_hash = hashlib.sha256(salt + text.encode()).hexdigest()
        return hmac.compare_digest(new_hash, hash_val)
