# Chapter 2 — Build the Voice Assistant

## 1. Install the project
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```
On Windows, activate with `.venv\\Scripts\\activate` and use `copy .env.example .env`.

## 2. Configure NanoGPT
Set `NANOGPT_API_KEY` in `.env`. The model and API base URL are configurable. This project uses the standard chat-completions endpoint.

## 3. Start the backend
```bash
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000 in a supported browser. Allow microphone access, press Start listening, and speak. You can also type and send a message.

## 4. Follow the code
- `config.py` reads environment settings.
- `client.py` sends text to NanoGPT and extracts the assistant response.
- `main.py` validates requests and exposes the API.
- `static/index.html` contains the browser speech pipeline.

## 5. Understand the browser code
The page checks whether `SpeechRecognition` or `webkitSpeechRecognition` exists. When available, it listens for a final transcript and sends that text to the backend. The answer is added to the conversation. If speech synthesis is available and the checkbox is enabled, the browser reads it aloud.

The typed form is a fallback when speech recognition is unavailable.

## 6. Test
```bash
pytest
```
Tests cover health, the page, request validation, and the missing-key configuration. They do not call the live NanoGPT API or require a microphone.

## 7. Try improvements
- Add a language selector for speech recognition.
- Add a conversation reset button.
- Add a push-to-talk interaction.
- Add a small conversation history in browser memory.
- Compare browser speech recognition with a dedicated STT service.

## Limitations
Speech recognition support differs across browsers. This app keeps no conversation history after a page refresh, does not stream model tokens, and does not store audio. A production system needs authentication, abuse prevention, robust error handling, consent, and a clear privacy policy.
