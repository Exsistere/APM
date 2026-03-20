from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from fastapi.staticfiles import StaticFiles
import shutil
import os

# import YOUR logic 
import embedder     # embedding code
import client   # query + gemini code

app = FastAPI()
templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# 1️⃣ File upload (PDF → embeddings)
@app.post("/upload", response_class=HTMLResponse)
async def upload_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # 🔹 Call your embedding logic
    embedder.embed_pdf(file_path)

    return (
        f'<div class="success">'
        f'✅ Indexed <b>{file.filename}</b>'
        f'</div>'
    )


# 2️⃣ Query → Gemini response
@app.post("/query", response_class=HTMLResponse)
async def query_llm(question: str = Form(...)):
    # 🔹 Call your Gemini + Chroma logic
    answer = client.user_query(question)
    print(answer)
    return f"""
    <div class="bot">
        <b>Gemini:</b><br>
        {answer}
    </div>
    """
