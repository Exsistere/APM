import chromadb
import os

def user_query(question: str) -> str:
    chroma_client = chromadb.HttpClient(host=os.getenv("CHROMA_HOST"), port=8005)

    collection = chroma_client.get_collection(name=os.getenv("CHROMA_COLLECTION_NAME"))

    results = collection.query(
        query_texts= question,
        n_results=1
    )
    return results

