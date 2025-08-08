from .sqlite_db import SQLiteDB
from .postgres_db import PostgresDB
from .mysql_db import MySQLDB
from .memory_db import MemoryDB

DB_ENGINES = {
    "sqlite": SQLiteDB,
    "postgres": PostgresDB,
    "mysql": MySQLDB,
    "memory": MemoryDB
}

def get_db(engine="sqlite", **kwargs):
    """Factory to get a DB connection object"""
    if engine not in DB_ENGINES:
        raise ValueError(f"Unsupported database engine: {engine}")
    return DB_ENGINES[engine](**kwargs)
