from apm import apm_core
class Pipeline_Package:
    def __init__(self, module, meta):
        self.module = module
        self.meta = meta
    
    def execute(self, **input):
        return self.module.execute(**input)

def load(name:str):
    ## Get pkg metadata
    metadata = apm_core.pkgresolver.resolve_package(name=name)
    
    ## Install pkg dependencies(requirements.txt)
    apm_core.dependency_resolver.install_requirements(metadata.pkg_path/"requirements.txt")
    
    ##load pkg env vars TODO: Global env pollution problem --> till then only one pipeline at a time
    apm_core.env_load.load_env(metadata.pkg_path)     
    
    ## load pkg entry file, env vars(override = True) 
    ## TODO add warning when two pkg have same env var names 
    module = apm_core.loader.load_pkg_entry(metadata)
    return Pipeline_Package(module, metadata)

# pkg = load("rag_chatbotv1")
# pkg.execute(query = "Hello")
