# AI Voice Assistant Starter

A beginner-friendly browser voice assistant powered by NanoGPT. The browser converts speech to text, FastAPI sends the text to NanoGPT, and the browser reads the response aloud.

## What you will learn

- The speech-to-text, LLM, and text-to-speech pipeline.
- How browser speech APIs work and why support varies.
- How a typed text backend can support voice and non-voice clients.
- How to handle microphone permissions and unsupported browsers.
- How to test the backend without a microphone or live model call.

## Run locally

    git clone https://github.com/milos-dev1/ai-voice-assistant-starter.git
    cd ai-voice-assistant-starter
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    cp .env.example .env

Add your NanoGPT API key to .env, then run:

    uvicorn app.main:app --reload

Open http://127.0.0.1:8000 in a browser that supports the Web Speech API. Allow microphone access.

## How it works

1. Browser speech recognition turns speech into a transcript.
2. The transcript is sent to POST /api/chat.
3. FastAPI calls the configured NanoGPT chat-completions model.
4. The browser displays and optionally speaks the answer.

## Tests and learning chapters

    pytest -q

- [Chapter 1 — How a Voice Assistant Works](docs/01-concepts.md)
- [Chapter 2 — Build the Voice Assistant](docs/02-build-guide.md)

## Privacy and limitations

Speech recognition support varies by browser and operating system. Browser speech services may process audio outside this application. This starter does not record or store raw audio. For production, add authentication, rate limits, privacy disclosures, conversation controls, and robust speech support.
