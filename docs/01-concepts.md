# Chapter 1 — How a Voice Assistant Works

## Three connected tasks
A simple voice assistant combines three stages:
1. **Speech-to-text (STT):** converts spoken audio into words.
2. **Language model:** interprets the words and creates a response.
3. **Text-to-speech (TTS):** reads the response aloud.

This starter uses browser APIs for STT and TTS, while NanoGPT generates the answer. That keeps the Python backend small and makes the pipeline easy to see.

## Architecture

```text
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
Browser speechSynthesis (TTS) + conversation display
```

## Browser speech APIs
The Web Speech API provides speech recognition and speech synthesis in supported browsers. Recognition support is not universal, and behavior can depend on the browser, operating system, and network. Some implementations may send audio to a browser vendor's speech service. Tell users clearly when this happens and obtain microphone permission.

## Why the backend uses text
The browser handles microphone access and speech conversion. The backend receives only the transcript, so this educational project does not need to upload or store raw audio. The backend can be reused by a mobile app or another interface later.

## Conversation quality
A useful voice assistant should answer clearly and briefly. Long responses are harder to listen to than read. The system prompt asks NanoGPT to keep answers concise, but model instructions are not a guarantee.

## Privacy and safety
Microphone access is sensitive. The app should make listening state visible, provide a stop button, and avoid recording without clear consent. Do not speak private information aloud in public. A production assistant needs authentication, rate limits, data-retention rules, and clear privacy disclosures.
