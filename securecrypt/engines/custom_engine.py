"""
CustomEngine
For custom encryption logic — allows user-defined methods.
"""

import hashlib
import os
import base64

class CustomEngine:
    def __init__(self, method="xor", key: bytes = None):
        self.method = method
        self.key = key or os.urandom(16)

    def crypt(self, text: str) -> str:
        """Encrypt based on selected method."""
        if self.method == "xor":
            encrypted = bytes([b ^ self.key[i % len(self.key)] for i, b in enumerate(text.encode())])
            return base64.b64encode(encrypted).decode()
        elif self.method == "reverse":
            return text[::-1]
        elif self.method == "md5":
            return hashlib.md5(text.encode()).hexdigest()
        else:
            raise ValueError(f"Unknown method: {self.method}")

    def compare(self, text: str, encrypted: str) -> bool:
        """Compare based on method."""
        return self.crypt(text) == encrypted
