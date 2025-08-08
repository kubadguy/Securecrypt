 # routes/__init__.py
"""
Route handling package for SecureCrypt.
Loads and executes encryption-related routes from `.securecrypt.allroutes`.
"""
from .loader import load_routes
from .parser import parse_routes
from .executor import execute_route

__all__ = ["load_routes", "parse_routes", "execute_route"]
