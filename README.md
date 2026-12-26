# Local-Audio-Transcriber 🎙️
The application allows users to upload audio files and convert spoken content into readable text using automatic speech recognition (ASR).

## Project Overview
Local Audio Transcriber is designed to make audio transcription simple, accessible, and privacy-conscious.
It uses the Faster-Whisper model to process audio locally on the CPU, eliminating the need for external transcription APIs.

## Features
 - Audio file uploads
 - Speak to Text
 - Support for MP3, WAV, M4A, MP4, MOV, and OGG formats
 - Local speech-to-text processing
 - Language confidence reporting
 - Downloadable text transcripts
 - Configurable Whisper model selection

## Technologies Used
 - Python	Core programming language
 - Streamlit	Web application interface
 - Faster-Whisper	Speech recognition

## Installation
### 1. Clone the repository
gh repo clone Shriram42/Local-Audio-Transcriber

### 2. Navigate to the project folder

cd Local-Audio-Transcriber

### 3. Install dependencies

pip install streamlit faster-whisper

### 4. Run the application

streamlit run app.py

## How It Works
1. Upload an audio file through the Streamlit interface.
2. The application temporarily saves the uploaded audio.
3. Faster-Whisper processes the audio locally.
4. Speech is converted into text.
5. The detected language and confidence are displayed.
6. Users can download the generated transcript.
