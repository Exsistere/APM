import yaml
from pydantic import BaseModel
from pathlib import Path
import os

REG_PATH = Path(r"C:\Users\Qb\OneDrive\Desktop\APM documentation and resources\apm\registry")
REG_PATH1= Path(os.path.dirname(os.path.abspath(__file__))).parent / "registry"
               
class Metadata(BaseModel): 
    name: str
    pkg_path: Path
    entry_path: Path
    version: str

def resolve_package(name: str) -> Metadata:
    reg_pkg_path = REG_PATH / f"{name}.yaml"
    if not reg_pkg_path.exists(): raise ValueError("resolve_package(): Package not found in registry")
    with open(reg_pkg_path, "r") as f:
        reg_meta = yaml.safe_load(f)
    pkg_path = Path(reg_meta["path"])
    pkg_meta_path = pkg_path/"apm.yaml"
    with open(pkg_meta_path,"r") as m:
        pkg_meta = yaml.safe_load(m)
    return Metadata(name=name, pkg_path=pkg_path, entry_path=Path(pkg_meta["entry_point"]), version=pkg_meta["version"])