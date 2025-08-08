# securecrypt/database/manager.py

from .sqlite_db import SQLiteDB
from .memory_db import MemoryDB
from .postgres_db import PostgresDB
from .mysql_db import MySQLDB
from .json_manager import JSONManager
from .base_db import BaseDB


class DatabaseManager:
    """
    Acts as a unified interface for all supported database backends.
    """

    def __init__(self, db_type="sqlite", **kwargs):
        """
        db_type: one of 'sqlite', 'memory', 'postgres', 'mysql', 'json'
        kwargs: database-specific connection arguments
        """
        self.db_type = db_type.lower()
        self.connection: BaseDB | None = None
        self._init_db(**kwargs)

    def _init_db(self, **kwargs):
        """Initializes the appropriate database backend."""
        if self.db_type == "sqlite":
            self.connection = SQLiteDB(**kwargs)
        elif self.db_type == "memory":
            self.connection = MemoryDB(**kwargs)
        elif self.db_type == "postgres":
            self.connection = PostgresDB(**kwargs)
        elif self.db_type == "mysql":
            self.connection = MySQLDB(**kwargs)
        elif self.db_type == "json":
            self.connection = JSONManager(**kwargs)
        else:
            raise ValueError(f"Unsupported database type: {self.db_type}")

    def connect(self):
        """Connects to the database (if needed)."""
        if self.connection:
            self.connection.connect()

    def close(self):
        """Closes the database connection."""
        if self.connection:
            self.connection.close()

    def insert(self, *args, **kwargs):
        return self.connection.insert(*args, **kwargs)

    def get(self, *args, **kwargs):
        return self.connection.get(*args, **kwargs)

    def update(self, *args, **kwargs):
        return self.connection.uspdate(*args, **kwargs)

    def delete(self, *args, **kwargs):
        return self.connection.delete(*args, **kwargs)


# Example usage:
if __name__ == "__main__":
    # SQLite example
    db = DatabaseManager(db_type="sqlite", db_path="data.sqlite")
    db.connect()
    db.insert("users", {"name": "Alice", "age": 30})
    print(db.get("users"))
    db.close()

    # JSON example
    json_db = DatabaseManager(db_type="json", file_path="data.json")
    json_db.insert("settings", {"theme": "dark"})
    print(json_db.get("settings"))
