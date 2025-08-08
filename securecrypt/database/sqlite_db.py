import sqlite3
from .base_db import BaseDB

class SQLiteDB(BaseDB):
    def __init__(self, db_path="securecrypt.sqlite", **kwargs):
        super().__init__(**kwargs)
        self.db_path = db_path
        self.connect()
        self.create_tables()

    def connect(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

    def create_tables(self):
        cur = self.conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password_hash TEXT
        )
        """)
        self.conn.commit()

    def insert_user(self, username, password_hash):
        cur = self.conn.cursor()
        cur.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
        self.conn.commit()

    def get_user(self, username):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        return cur.fetchone()

    def close(self):
        if self.conn:
            self.conn.close()
