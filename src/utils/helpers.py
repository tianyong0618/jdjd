import os
import platform

def get_platform():
    return platform.system().lower()

def expand_path(path: str) -> str:
    path = os.path.expanduser(path)
    path = os.path.expandvars(path)
    return path

def ensure_directory(directory: str):
    os.makedirs(directory, exist_ok=True)