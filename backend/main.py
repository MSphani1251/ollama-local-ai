from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import requests
from pypdf import PdfReader
import io
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Prompt(BaseModel):
    message: str

# IMPORTANT: localhost (not docker service name)
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"

# ---------------- CHAT STREAMING ----------------

@app.post("/chat-stream")
def chat_stream(prompt: Prompt):

    def generate():
        payload = {
            "model": MODEL_NAME,
            "prompt": prompt.message,
            "stream": True
        }

        with requests.post(OLLAMA_URL, json=payload, stream=True) as r:
            for line in r.iter_lines():
                if not line:
                    continue

                try:
                    data = json.loads(line.decode("utf-8"))
                except json.JSONDecodeError:
                    continue

                if "response" in data:
                    yield data["response"]

    return StreamingResponse(generate(), media_type="text/plain")

# ---------------- CHAT NORMAL ----------------

@app.post("/chat")
def chat(prompt: Prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt.message,
        "stream": False
    }
    r = requests.post(OLLAMA_URL, json=payload)
    return {"reply": r.json().get("response", "")}

# ---------------- RESUME TEXT ----------------

@app.post("/analyze-resume")
def analyze_resume(prompt: Prompt):
    analysis_prompt = f"""
You are a senior technical recruiter.

Return output in this format:

STRENGTHS:
- points

WEAKNESSES:
- points

MISSING SKILLS:
- points

IMPROVEMENT SUGGESTIONS:
- actions

RESUME:
{prompt.message}
"""
    payload = {
        "model": MODEL_NAME,
        "prompt": analysis_prompt,
        "stream": False
    }
    r = requests.post(OLLAMA_URL, json=payload)
    return {"analysis": r.json().get("response", "")}

# ---------------- RESUME PDF ----------------

@app.post("/analyze-resume-pdf")
async def analyze_resume_pdf(file: UploadFile = File(...)):
    content = await file.read()
    reader = PdfReader(io.BytesIO(content))

    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"

    analysis_prompt = f"""
You are a senior technical recruiter.

Analyze this resume:

{text}
"""
    payload = {
        "model": MODEL_NAME,
        "prompt": analysis_prompt,
        "stream": False
    }
    r = requests.post(OLLAMA_URL, json=payload)
    return {"analysis": r.json().get("response", "")}
