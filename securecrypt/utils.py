# securecrypt/utils.py
"""
Utility helper functions for SecureCrypt.
"""

import os
import shutil
import hashlib
import importlib
import subprocess
import random
import string


def dynamic_import(module_name):
    """Dynamically import a module."""
    return importlib.import_module(module_name)


def file_exists(path):
    """Check if file exists."""
    return os.path.exists(path)


def sha256_hash(text):
    """Return SHA256 hash of text."""
    return hashlib.sha256(text.encode()).hexdigest()


def random_string(length=16):
    """Generate a random string."""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


def run_subprocess(command):
    """Run a subprocess command."""
    return subprocess.run(command, shell=True, capture_output=True, text=True)


def clone_git_repo(repo_url, dest_path):
    """Clone a git repository."""
    if os.path.exists(dest_path):
        shutil.rmtree(dest_path)
    return subprocess.run(f"git clone {repo_url} {dest_path}", shell=True)


def ensure_dir(path):
    """Ensure a directory exists."""
    if not os.path.exists(path):
        os.makedirs(path)
