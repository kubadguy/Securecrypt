# securecrypt/__init__.py
"""
SecureCrypt package initializer.
"""

from .core import SecureCrypt
from . import config
from . import utils

__version__ = config.VERSION
__author__ = config.AUTHOR

__all__ = ["SecureCrypt", "config", "utils"]
