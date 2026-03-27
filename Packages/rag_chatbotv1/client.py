import chromadb
import os
import json
from google import genai
from google.genai import types

def ask_gemini(contents: str, system_prompt: str) -> str:
    client = genai.Client(api_key="AIzaSyCmfRwrZuZhOnkQJNjrUEk-upHJAUkLVu8")
    response = client.models.generate_content(model="gemini-2.5-flash", contents=contents, config= types.GenerateContentConfig(system_instruction=system_prompt))
    return response

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(BASE_DIR, "prompt.json")

def load_prompt_template():
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def render_prompt(template, query, context):
    system_prompt = template["system"]
    user_prompt = template["user"] \
        .replace("{{query}}", query) \
        .replace("{{context}}", context)

    return system_prompt, user_prompt

def user_query(question: str) -> str:
    chroma_client = chromadb.HttpClient(host="localhost", port=8005)

    collection = chroma_client.get_collection(name="Collection1")

    results = collection.query(
        query_texts= question,
        n_results=1
    )
    template = load_prompt_template()
    system_prompt, user_prompt = render_prompt(template, question, str(results["documents"]))
    response = ask_gemini(user_prompt, system_prompt)
    return response

