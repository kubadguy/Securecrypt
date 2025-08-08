# securecrypt/core.py
"""
Core SecureCrypt functions.
"""

from . import config
from .utils import dynamic_import


class SecureCrypt:
    def __init__(self, engine_name=None):
        self.engine_name = engine_name or config.DEFAULT_ENGINE
        self.engine = self._load_engine(self.engine_name)

    def _load_engine(self, name):
        """Load an engine by name."""
        if name not in config.ENGINES:
            raise ValueError(f"Engine '{name}' not found.")
        module = dynamic_import(config.ENGINES[name])
        return module.Engine()

    def set_engine(self, name):
        """Switch encryption engine."""
        self.engine_name = name
        self.engine = self._load_engine(name)

    def crypt(self, text, db=False, goto=None):
        """Encrypt text, optionally store in DB or go to route."""
        result = self.engine.crypt(text)
        if db:
            from .database.manager import DatabaseManager
            dbm = DatabaseManager()
            dbm.store_encryption(text, result, self.engine_name)
        if goto:
            from .routes.executor import execute_route
            execute_route(goto)
        return result

    def compare(self, plain_text, hashed):
        """Compare plain text with hash."""
        return self.engine.compare(plain_text, hashed)

    def connect(self, routes_path=None):
        """Load and connect routes."""
        from .routes.loader import load_routes
        return load_routes(routes_path or config.ROUTES_FILE)
