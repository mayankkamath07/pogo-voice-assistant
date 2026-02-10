# 🧠 Pogo Voice Assistant (Python)

A voice-controlled desktop assistant built using Python.

## Features
- Wake word detection ("Pogo")
- Open websites (Google, YouTube, LinkedIn)
- Play music from custom library
- Fetch latest technology news
- AI responses using Google Gemini
- Voice output using pyttsx3

## Technologies Used
- speech_recognition
- pyttsx3
- requests
- google-generativeai
- NewsData API

## Setup

1. Clone the repository
2. Install dependencies:

pip install -r requirements.txt

3. Set environment variables:

Windows (PowerShell):
setx GEMINI_API_KEY "your_key"
setx NEWSDATA_API_KEY "your_key"

4. Run:

python main.py
