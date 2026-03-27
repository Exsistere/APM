from pathlib import Path
import subprocess
import json
import sys
import hashlib
INSTALLED = set()
CACHE_FILE = Path("apm_cache/installed.json")

def load_cache():
    if CACHE_FILE.exists():
        return json.loads(CACHE_FILE.read_text())
    return {}

def save_cache(cache):
    CACHE_FILE.parent.mkdir(exist_ok=True)
    CACHE_FILE.write_text(json.dumps(cache, indent=2))

def get_requirements_hash(req_path: Path)-> str:
    content = req_path.read_bytes()
    return hashlib.sha256(content).hexdigest()

def install_requirements(path: Path)->None:
    
    cache = load_cache()
    req_hash = get_requirements_hash(path)
    if req_hash in cache:
        return
    print(f"Cache:{cache}, HASH:{req_hash}")
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "--dry-run", "-r", str(path)],
        capture_output=True,
        text=True
    )
    if result.returncode!=0:
        raise RuntimeError(
            f"Dependency conflict detected:\n{result.stderr}"
        )
    
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-r", str(path)],
        check=True
    )
    
    cache[req_hash] = True
    save_cache(cache)