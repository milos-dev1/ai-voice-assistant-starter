# Chapter 2 — Build the AI Voice Assistant

This chapter maps the voice pipeline to the repository and explains how to run and test each part without requiring a microphone or a paid NanoGPT request.

## 1. Install the project

Use Python 3.10 or newer.

    git clone https://github.com/milos-dev1/ai-voice-assistant-starter.git
    cd ai-voice-assistant-starter
    python3 -m venv .venv
    source .venv/bin/activate
    # Windows PowerShell: .venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -e ".[dev]"
    cp .env.example .env

Set NANOGPT_API_KEY in .env. The model and API base URL are configurable.

## 2. Understand the project structure

    app/
      config.py       Environment settings and message length limit
      client.py       NanoGPT chat-completions client
      main.py         FastAPI routes and request validation
      static/
        index.html    Browser UI, speech recognition, and speech synthesis
    tests/
      test_api.py     API route and validation tests
      test_client.py  Provider-client tests
    docs/
      01-concepts.md
      02-build-guide.md

The browser owns microphone access and speech synthesis. The backend receives text and calls NanoGPT. This division keeps the API simple.

## 3. Milestone A — Configure NanoGPT

Files: app/config.py and .env.example.

The settings object reads the API key, base URL, model ID, and maximum message length. Keep credentials in the backend environment. Never place the API key in the HTML or browser JavaScript.

## 4. Milestone B — Build the model client

File: app/client.py.

The NanoGPT client sends a chat-completions request with a system message and the user's transcript. The system message asks for clear, concise answers because the result may be spoken aloud.

The client extracts the assistant message from the provider response. It does not know whether the text came from speech recognition or typed input; both are just messages.

## 5. Milestone C — Expose a text API

File: app/main.py.

FastAPI exposes:
- GET /health — a basic health check.
- GET / — serves the browser interface.
- POST /api/chat — validates a message and returns the model's answer.

The API strips whitespace and enforces a maximum message length. This is a small input boundary that prevents unexpectedly large requests.

The route uses a normal synchronous handler for the synchronous HTTP client. FastAPI runs synchronous route handlers in its worker thread pool rather than blocking the event loop.

## 6. Milestone D — Add speech recognition in the browser

File: app/static/index.html.

The page checks whether SpeechRecognition or webkitSpeechRecognition exists. If neither is available, it disables the listening control and leaves the typed-message form available.

When recognition starts, the page:
- Disables the Start button.
- Enables the Stop button.
- Shows a visible listening status.

When a final transcript arrives, the browser places it in the message field and sends it to the backend. Recognition errors are displayed to the user, and the end event restores the controls.

The transcript is ordinary text. It is not proof that the user said exactly those words, so the user should be able to review or correct it in a more complete interface.

## 7. Milestone E — Add speech synthesis

The page uses the browser's speechSynthesis API to read the assistant response aloud when the option is enabled.

Before speaking a new response, the page cancels existing speech. This prevents multiple utterances from overlapping if the user submits another message quickly.

Speech synthesis voices and pronunciation vary by browser and operating system. A production application may need a voice selector, language handling, and a way to stop playback.

## 8. Run the application

    uvicorn app.main:app --reload

Open http://127.0.0.1:8000 in a browser with Web Speech API support. Allow microphone access, press Start listening, and speak. You can also type a message and submit it.

If recognition is unavailable, the typed form should still work.

## 9. Run tests

    pytest -q

The tests cover health, the page, request validation, missing-key configuration, and the NanoGPT client response handling. They do not call the live NanoGPT API or require a microphone.

A browser speech test is best performed manually because microphone permissions and recognition services depend on the user's browser and environment.

## 10. Suggested Git commit learning sequence

Study the project history in this order:
1. Project scaffold and configuration.
2. NanoGPT client.
3. FastAPI chat endpoint.
4. Browser typed-chat interface.
5. Speech recognition.
6. Speech synthesis and listening controls.
7. Tests and documentation.

Each milestone adds one visible part of the pipeline. Try the typed chat before enabling speech; this isolates backend problems from browser microphone problems.

## 11. Experiments

1. Change the system prompt to request shorter spoken answers.
2. Try a different recognition language.
3. Compare the transcript with what you actually said.
4. Add a button to cancel speech synthesis.
5. Add a conversation reset control.
6. Add push-to-talk rather than continuous listening.
7. Measure the time from submission to the first spoken word.
8. Add a clear privacy notice explaining the browser's speech-recognition behavior.

## 12. Common troubleshooting

- If Start listening is disabled, the browser may not support SpeechRecognition.
- If microphone permission is denied, check the browser's site permissions.
- If no transcript appears, check the recognition status and selected language.
- If typed chat fails too, inspect the FastAPI response and NanoGPT configuration.
- If the answer appears but is not spoken, check browser speechSynthesis support and the Read answers aloud option.
- If a name is pronounced poorly, try spelling it phonetically or selecting a different voice where supported.

## 13. Limitations and production considerations

This app keeps no conversation history after a page refresh, does not stream model tokens, and does not store raw audio. Browser recognition support differs, and some implementations may process audio through an external service.

A production system needs authentication, abuse prevention, robust error handling, consent and privacy disclosures, clear retention rules, and monitoring. If audio is sent to a server-side STT provider, add explicit upload limits, secure transport, and deletion controls.

You have completed the starter when typed chat works, speech recognition can produce a transcript in a supported browser, NanoGPT returns an answer, speech synthesis can read it aloud, and the automated tests pass.
