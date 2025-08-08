# routes/executor.py
import importlib.util
import subprocess
import os
import random
import string

from ..engines import skycrypt, hashcrypt

def execute_route(route):
    """
    Executes a parsed route block.
    Args:
        route (dict): Parsed route data from parser.
    """
    for line in route["lines"]:
        if line.startswith("gotake("):
            file_path = line[len("gotake("):-1].strip('"\' ')
            _execute_gotake(file_path)

        elif line.startswith("func {"):
            _execute_inline_func(route["raw"])

        elif line.startswith("randikle()"):
            _execute_randikle()

        elif line.startswith("load("):
            lib = line[len("load("):-1].strip('"\' ')
            _execute_load(lib)

        elif line.startswith("gitpull("):
            repo_url = line[len("gitpull("):-1].strip('"\' ')
            _execute_gitpull(repo_url)

        else:
            print(f"[WARN] Unknown route command: {line}")

def _execute_gotake(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File '{file_path}' not found for gotake().")
    spec = importlib.util.spec_from_file_location("custom_module", file_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if hasattr(module, "crypt"):
        encrypted = module.crypt("Hello SecureCrypt!")
        print(f"[gotake] Output: {encrypted}")
    else:
        print("[gotake] No 'crypt' function found.")

def _execute_inline_func(code_block):
    code_inside = code_block.split("{", 1)[1].rsplit("}", 1)[0]
    exec(code_inside, globals())

def _execute_randikle():
    random_key = ''.join(random.choices(string.ascii_letters + string.digits, k=64))
    encrypted = skycrypt.crypt(random_key)
    print(f"[randikle] Generated: {encrypted}")

def _execute_load(lib_name):
    try:
        mod = importlib.import_module(lib_name)
        print(f"[load] Successfully loaded library '{lib_name}'")
    except ImportError:
        print(f"[load] Failed to load '{lib_name}'")

def _execute_gitpull(repo_url):
    subprocess.run(["git", "clone", repo_url], check=False)
    print(f"[gitpull] Cloned repository: {repo_url}")

