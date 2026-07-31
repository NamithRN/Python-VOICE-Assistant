#!/usr/bin/env python3
"""
Voice Assistant using NVIDIA NIM API for speech-to-text, LLM, and text-to-speech.
"""

import sys
import os

# Try to import required modules, if missing, print helpful message and exit
try:
    import os
    import sys
    import time
    import json
    import threading
    import queue
    import requests
    import speech_recognition as sr
    import pyttsx3
    from dotenv import load_dotenv
except ImportError as e:
    print(f"Missing required package: {e.name}")
    print("Please install the required packages by running:")
    print("    pip install -r requirements.txt")
    sys.exit(1)

# Load environment variables from .env file
load_dotenv()

# Configuration
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")
if not NVIDIA_API_KEY:
    print("Error: NVIDIA_API_KEY not found in environment variables.")
    print("Please create a .env file with NVIDIA_API_KEY=your_key_here")
    sys.exit(1)

NVIDIA_API_BASE = "https://api.nvidia.com/v1"
CHAT_MODEL = "nemotron-3-8b-chat"  # Example; adjust if needed
TTS_MODEL = "tts-1"  # Example TTS model; adjust if needed

# Initialize speech recognizer
recognizer = sr.Recognizer()
microphone = sr.Microphone()

# Initialize text-to-speech engine
tts_engine = pyttsx3.init()
tts_engine.setProperty('rate', 150)  # Speed of speech
tts_engine.setProperty('volume', 0.9)  # Volume level (0.0 to 1.0)

# Conversation history
conversation_history = [
    {"role": "system", "content": "You are a helpful AI assistant. Keep responses concise and friendly."}
]

def listen_for_speech():
    """Listen to microphone input and return recognized text."""
    with microphone as source:
        print("Adjusting for ambient noise...", end="", flush=True)
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print(" done.")
        print("Listening... (speak now)")
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            print("Processing speech...")
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except sr.WaitTimeoutError:
            print("Listening timed out. No speech detected.")
            return None
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
            return None
        except sr.RequestError as e:
            print(f"Could not request results from speech recognition service; {e}")
            return None

def get_ai_response(user_input):
    """Send user input to NVIDIA NIM chat API and get response."""
    global conversation_history
    conversation_history.append({"role": "user", "content": user_input})
    
    headers = {
        "Authorization": f"Bearer {NVIDIA_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": CHAT_MODEL,
        "messages": conversation_history,
        "temperature": 0.7,
        "max_tokens": 150,
        "top_p": 0.9,
        "stream": False
    }
    
    try:
        response = requests.post(f"{NVIDIA_API_BASE}/chat/completions", headers=headers, json=payload)
        response.raise_for_status()
        result = response.json()
        assistant_message = result["choices"][0]["message"]["content"]
        conversation_history.append({"role": "assistant", "content": assistant_message})
        return assistant_message
    except Exception as e:
        print(f"Error calling NVIDIA API: {e}")
        return "Sorry, I encountered an error processing your request."

def speak_text(text):
    """Convert text to speech using pyttsx3."""
    print(f"Assistant: {text}")
    tts_engine.say(text)
    tts_engine.runAndWait()

def main():
    print("Voice Assistant started. Say 'exit' or 'quit' to stop.")
    speak_text("Hello! I am your voice assistant. How can I help you today?")
    
    while True:
        user_input = listen_for_speech()
        if user_input is None:
            continue
        if user_input.lower() in ["exit", "quit", "stop", "goodbye"]:
            speak_text("Goodbye! Have a great day.")
            break
        
        # Get AI response
        response = get_ai_response(user_input)
        # Speak response
        speak_text(response)

if __name__ == "__main__":
    main()
