# Local AI Assistant & Resume Analyzer (GPU-Accelerated)

I built this project to understand how modern AI systems work **end to end**, not just by calling cloud APIs, but by running everything **locally on my own machine**.

This is a full-stack AI application that uses open-source LLMs through Ollama.  
It supports real-time streaming chat responses and resume analysis (text and PDF), with a strong focus on **privacy and system design**.

---

## What this project does

- A chat interface where AI responses stream live as they are generated  
- A resume analyzer that gives structured, recruiter-style feedback  
- Runs fully offline using a local LLM (no OpenAI / cloud APIs)  
- Dark-themed UI designed for developers  
- Can be run normally or using Docker

---

## Features

- **Streaming AI Chat**
  - Responses appear gradually instead of waiting for the full output
  - Implemented using FastAPI streaming and browser fetch streams

- **Resume Analyzer**
  - Paste resume text or upload a PDF
  - Returns strengths, weaknesses, missing skills, and suggestions

- **Privacy-First**
  - No data leaves the system
  - All AI inference runs locally on CPU/GPU

- **Dark Mode UI**
  - Clean, minimal, developer-friendly interface

- **Docker Ready**
  - Frontend, backend, and LLM can be orchestrated using Docker Compose

---

## Tech Stack

### Frontend
- React
- JavaScript
- Fetch API (for streaming responses)
- Custom dark theme

### Backend
- Python
- FastAPI
- StreamingResponse
- PDF parsing using pypdf

### AI & Infrastructure
- Ollama
- Mistral LLM (configurable)
- Docker & Docker Compose

---

## Architecture Overview
React Frontend
|
| HTTP (Streaming / JSON)
v
FastAPI Backend
|
| Local API call
v
Ollama (Local LLM Engine)
|
v
Local GPU / CPU



---

## How to run the project locally

### Prerequisites
- Node.js (18+)
- Python (3.10+)
- Ollama installed on the system
- Docker (optional)

---

### Run Ollama
```bash
ollama pull mistral
ollama run mistral


cd backend
pip install -r requirements.txt
uvicorn main:app --reload

cd frontend
npm install
npm start

http://localhost:3000


##Running with Docker (optional)

###From the project root:
docker compose up --build


##What I learned from this project: 

-> How to stream AI responses token-by-token

-> How local LLM inference works

-> How to design a privacy-first AI system

-> Full-stack integration between React, FastAPI, and AI models

-> Docker-based system orchestration


SCREENSHOTS
![alt text](image-1.png)
