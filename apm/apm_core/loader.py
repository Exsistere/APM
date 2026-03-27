import importlib.util
import sys
from .pkgresolver import Metadata
from pathlib import Path
import types


def ensure_package(pkg_name, Path=None):
    if pkg_name not in sys.modules:
        module = types.ModuleType(pkg_name)
        if Path:
            module.__path__= [str(Path)]
        else: 
            module.__path__=[]
        sys.modules[pkg_name] = module
ensure_package("apm")
ensure_package("apm.registry")        

def load_pkg_entry(metadata: Metadata):
    
    file_path = str(metadata.pkg_path/f"{metadata.entry_path}")
    module_name = f"apm.registry.{metadata.name}.{metadata.entry_path}"
    
    ensure_package(f"apm.registry.{metadata.name}", metadata.pkg_path)
    
    def load_module():        
        spec = importlib.util.spec_from_file_location(name=module_name, location=file_path)
        if spec is None or spec.loader is None:
            raise ImportError(f"Cannot load spec for {module_name}")
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
        return module    
    try:
        return load_module()
    
    except ModuleNotFoundError as e:
        print(f"[Fallback] Retrying due to missing module: {e.name}")
        pkg_path = str(metadata.pkg_path)
        sys.path.insert(0, pkg_path)    
        try:
            sys.modules.pop(module_name, None)
            return load_module()
        finally:
            sys.path.remove(pkg_path)