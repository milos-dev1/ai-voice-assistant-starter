# Chapter 1 — How a Voice Assistant Works

This chapter explains the three main stages of a voice assistant, where the browser fits, and what privacy and usability questions appear when an application uses a microphone.

## 1. Three connected tasks

A simple voice assistant combines three stages:

1. **Speech-to-text (STT):** converts spoken audio into words.
2. **Language model:** interprets the words and creates a response.
3. **Text-to-speech (TTS):** reads the response aloud.

The stages are separate. Speech recognition can make a transcription mistake even when the language model is correct. The language model can misunderstand a correct transcript. Speech synthesis can pronounce names or technical terms poorly.

When debugging a voice assistant, inspect each stage independently.

## 2. Architecture in this starter

This starter uses browser APIs for speech recognition and speech synthesis, while NanoGPT generates the answer. The backend receives text, not raw microphone audio.

    Microphone
       |
       v
    Browser SpeechRecognition (STT)
       |
       v
    Transcript text
       |
       v
    FastAPI /api/chat
       |
       v
    NanoGPT chat-completions API
       |
       v
    Assistant response text
       |
       v
    Browser speechSynthesis (TTS)
       |
       v
    User hears the answer

This keeps the Python backend small and makes the speech pipeline easy to see.

## 3. Browser speech APIs

The Web Speech API provides speech recognition and speech synthesis in supported browsers. Recognition support is not universal. Behavior can depend on the browser, operating system, language, and network connection.

Some browser implementations may send audio to a browser vendor's speech service. This means that "the backend receives only text" does not necessarily mean that audio stays entirely on the user's device. Explain this behavior to users and review the browser/provider privacy terms.

Microphone permission should be requested only when the user starts listening. The interface should make the listening state visible and provide a clear way to stop.

## 4. Why the backend uses text

The browser handles microphone access and speech conversion. The backend receives the transcript and sends it to NanoGPT. This design has several benefits:
- No raw audio upload is required by this backend.
- The model client can be reused by a typed chat interface.
- The API is easier to test without a microphone.
- A future mobile client can send text to the same endpoint.

A different design would send audio to a server-side speech-recognition service. That may offer more consistent support, but it adds audio transport, storage, privacy, and provider-cost considerations.

## 5. Conversation quality and latency

A voice assistant should usually answer more briefly than a text assistant. Long responses are harder to listen to than read. The system prompt asks NanoGPT to keep answers clear and concise, but a prompt is not a guarantee.

The time a user experiences includes:
- Speech recognition time.
- Network time to the backend.
- Model response time.
- Time to begin speech synthesis.

A production assistant may need streaming responses so it can start speaking before the complete answer has been generated. This starter waits for a complete response to keep the example simple.

## 6. Error handling

A useful interface should distinguish:
- Browser does not support speech recognition.
- Microphone permission was denied.
- Recognition stopped or returned no transcript.
- Backend request failed.
- NanoGPT provider request failed.
- Speech synthesis is unavailable.

Typed input is an important fallback. It lets users continue using the assistant even when the browser cannot access speech recognition.

## 7. Privacy and safety

Microphone access is sensitive. The app should make listening state visible, provide a stop control, and avoid recording without clear consent. Do not speak private information aloud in public.

A production system should explain whether audio is processed locally or sent to a third-party speech service, whether transcripts are stored, how long they are retained, and how a user can delete them.

## 8. What this project does not include

This starter does not upload raw audio to the Python backend, keep durable conversation history, stream model tokens, or implement a dedicated speech-recognition provider. It demonstrates the simplest browser-to-text-to-model-to-speech flow.

## Check your understanding

1. What are STT and TTS?
2. Why can a voice assistant fail even when the language model is working?
3. Why does this backend receive text instead of audio?
4. Why is browser speech recognition support not guaranteed?
5. What privacy information should be explained before enabling a microphone?

**Next:** Chapter 2 follows the browser code, FastAPI endpoint, NanoGPT client, and tests.
