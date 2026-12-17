"""FastAPI backend for the browser-based voice assistant."""
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from app.client import NanoGPTClient
from app.config import settings

app = FastAPI(title="AI Voice Assistant Starter", version="0.1.0")

class ChatRequest(BaseModel):
    message: str = Field(min_length=1)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/", response_class=HTMLResponse)
def home():
    return HTMLResponse((Path(__file__).parent / "static" / "index.html").read_text(encoding="utf-8"))

@app.post("/api/chat")
def chat(request: ChatRequest):
    message = request.message.strip()
    if not message:
        raise HTTPException(status_code=400, detail="Please say or type a message.")
    if len(message) > settings.max_message_chars:
        raise HTTPException(status_code=413, detail=f"Message is too long. Maximum is {settings.max_message_chars} characters.")
    try:
        client = NanoGPTClient(settings.api_key, settings.base_url, settings.model)
        answer = client.reply(message)
        return {"answer": answer, "model": settings.model}
    except ValueError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail="The AI request failed. Check provider settings and try again.") from exc
