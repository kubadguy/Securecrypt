import psycopg2
from .base_db import BaseDB

class PostgresDB(BaseDB):
    def __init__(self, dbname="securecrypt", user="postgres", password="", host="localhost", port=5432, **kwargs):
        super().__init__(**kwargs)
        self.params = dict(dbname=dbname, user=user, password=password, host=host, port=port)
        self.connect()
        self.create_tables()

    def connect(self):
        self.conn = psycopg2.connect(**self.params)

    def create_tables(self):
        cur = self.conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username TEXT UNIQUE,
            password_hash TEXT
        )
        """)
        self.conn.commit()

    def insert_user(self, username, password_hash):
        cur = self.conn.cursor()
        cur.execute("INSERT INTO users (username, password_hash) VALUES (%s, %s)", (username, password_hash))
        self.conn.commit()

    def get_user(self, username):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = %s", (username,))
        return cur.fetchone()

    def close(self):
        if self.conn:
            self.conn.close()
