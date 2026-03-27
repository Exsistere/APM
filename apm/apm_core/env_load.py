from pathlib import Path
import os

def load_env(path:Path):
    env_file = path/ ".env"
    if not env_file.exists():
        return
    
    for line in env_file.read_text().splitlines():
        line = line.strip()

        if not line or line.startswith("#"):
            continue
        
        key, _, value = line.partition("=")
        os.environ[key.strip()] = value.strip()
        print("env vars loaded")