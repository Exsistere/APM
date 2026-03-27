from typing import TypedDict, Optional
from . import embedder
import client

class Pipeline:
    def __init__(self):
        self.embedded_doc_path :list[str] = []
    def execute(self, query: str, doc_path: str = None):
        try :
            if doc_path and doc_path not in self.embedded_doc_path:
                embedder.embed_pdf(doc_path)
                self.embedded_doc_path.append(doc_path)
            if not self.embedded_doc_path: 
                raise ValueError("No documents laoded")
            output = client.user_query(query)
            
            return {
                "output": output
            }
        except Exception as e: 
            print(f"Pipeline.execute error: {e}")
            raise 

pipeline = Pipeline()

def execute(**input):
    """
    Executes the pipeline with the provided configuration
    
    Args:
        **input: Keyword arguments passed to the pipeline.
        \n\tquery (str): user search query
        \n\tdoc_path(str, optional): Path to the document folder. Defaults to None.
    """
    if "query" not in input:
        raise ValueError("missing required input: query")
    try: 
        return pipeline.execute(**input)
    except Exception as e:
        print(f"APM execution error: {e}")
        raise RuntimeError("Pipeline execution failed")