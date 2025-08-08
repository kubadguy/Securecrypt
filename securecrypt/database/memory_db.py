from .base_db import BaseDB

class MemoryDB(BaseDB):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.users = {}

    def connect(self):
        pass  # Nothing to connect in memory

    def create_tables(self):
        pass  # No tables needed

    def insert_user(self, username, password_hash):
        self.users[username] = password_hash

    def get_user(self, username):
        if username in self.users:
            return {"username": username, "password_hash": self.users[username]}
        return None

    def close(self):
        pass  # No connection to close
