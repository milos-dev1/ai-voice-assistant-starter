# AI Voice Assistant Starter

A beginner-friendly browser voice assistant powered by NanoGPT. The browser converts speech to text, FastAPI sends the text to NanoGPT, and the browser reads the response aloud.

## What you will learn
- The speech-to-text, LLM, and text-to-speech pipeline.
- How browser speech APIs work.
- How to connect a simple FastAPI backend to NanoGPT.
- How to handle microphone permissions and unsupported browsers.
- How to test the backend without a live model call.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
# Add your NanoGPT API key
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000 in a browser that supports the Web Speech API (Chrome is a common choice). Allow microphone access.

## How it works
1. Browser speech recognition turns your voice into text.
2. The transcript is sent to `POST /api/chat`.
3. FastAPI calls the configured NanoGPT chat-completions model.
4. The browser displays and speaks the answer.

## Important notes
Speech recognition support varies by browser and operating system. Browser speech services may process audio outside this application. This starter does not record or store audio. For production, add authentication, rate limiting, privacy disclosures, conversation controls, and robust speech support.
