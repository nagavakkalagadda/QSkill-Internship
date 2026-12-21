"""Slab 2 - Task 4: Voice-Activated Personal Assistant (Slab 2).

Features: voice input (speech recognition), reminders (stored in a JSON file),
weather via Open-Meteo (no API key needed), news via a configurable source,
and text-to-speech replies.

Run:
    python assistant.py

Requirements:
    pip install SpeechRecognition pyttsx3
    Also on Windows: pip install pyaudio
    For news: set NEWS_API_KEY in the environment (free key at newsapi.org),
              or press Ctrl+C / type "exit" without the key.
    For weather: no key needed.
"""
import json
import os
import random
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

import requests
import speech_recognition as sr

BASE = Path(__file__).resolve().parent
REMINDERS_FILE = BASE / "reminders.json"
CITY = os.environ.get("CITY", "Mumbai")

try:
    import pyttsx3
except ImportError:  # pragma: no cover
    pyttsx3 = None


def speak(text):
    print(f"Assistant: {text}")
    if pyttsx3 is None:
        return
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"[TTS unavailable: {e}]")


def save_reminder(text):
    reminders = []
    if REMINDERS_FILE.exists():
        reminders = json.loads(REMINDERS_FILE.read_text())
    reminders.append({"text": text, "created": datetime.now().isoformat()})
    REMINDERS_FILE.write_text(json.dumps(reminders, indent=2))
    return len(reminders)


def load_reminders():
    if REMINDERS_FILE.exists():
        try:
            return json.loads(REMINDERS_FILE.read_text())
        except Exception:
            return []
    return []


def check_weather(city):
    try:
        geo = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={"latitude": 0, "longitude": 0, "current_weather": True},
            timeout=10,
        )
        # First resolve coordinates, then fetch weather - keeps the call key-free.
        loc = requests.get("https://geocoding-api.open-meteo.com/v1/search",
                           params={"name": city, "count": 1}, timeout=10)
        loc.raise_for_status()
        results = loc.json().get("results") or []
        if not results:
            return f"I couldn't find coordinates for {city}."
        lat, lon = results[0]["latitude"], results[0]["longitude"]
        w = requests.get("https://api.open-meteo.com/v1/forecast",
                         params={"latitude": lat, "longitude": lon,
                                 "current_weather": True}, timeout=10)
        w.raise_for_status()
        cw = w.json()["current_weather"]
        return f"The weather in {city} is now {cw['temperature']}°C with wind {cw['windspeed']} km/h."
    except Exception as e:
        return f"Sorry, I couldn't fetch the weather ({e})."


def fetch_news(country="in"):
    api_key = os.environ.get("NEWS_API_KEY")
    if not api_key:
        return ("News is disabled. Set NEWS_API_KEY (free at newsapi.org) or "
                "ask me to skip the news.")
    try:
        r = requests.get(
            "https://newsapi.org/v2/top-headlines",
            params={"country": country, "apiKey": api_key, "pageSize": 3},
            timeout=10,
        )
        r.raise_for_status()
        articles = r.json().get("articles") or []
        if not articles:
            return "No news headlines found."
        parts = []
        for a in articles[:3]:
            title = a.get("title") or "Untitled"
            if title.endswith("[Google News] - -"):
                title = title[: -len("[Google News] - -")]
            parts.append(f"{title}")
        return "Top headlines: " + "; ".join(parts)
    except Exception as e:
        return f"Sorry, the news service failed ({e})."


def recognise(recognizer, mic):
    try:
        audio = recognizer.listen(mic, timeout=10, phrase_time_limit=15)
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        return None  # couldn't understand
    except sr.RequestError as e:
        print(f"[Google API error: {e}]")
        return None
    except Exception as e:
        print(f"[listen error: {e}]")
        return None


def handle_command(text):
    t = text.lower()
    if any(k in t for k in ("exit", "quit", "stop")):
        return False
    if "remind" in t or "reminder" in t:
        body = t.split("remind", 1)[-1].strip()
        if body.startswith("me "):
            body = body[3:]
        body = body.strip(" ,.:")
        if body:
            n = save_reminder(body)
            speak(f"Got it. I've saved {n} reminder(s).")
        else:
            speak("What would you like me to remind you about?")
    elif "weather" in t:
        speak(check_weather(CITY))
    elif "news" in t:
        speak(fetch_news())
    elif "time" in t:
        speak(f"The time is {datetime.now().strftime('%I:%M %p')}.")
    elif "date" in t:
        speak(f"Today's date is {datetime.now().strftime('%d %B %Y')}.")
    elif "joke" in t:
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "There are 10 types of people: those who understand binary and those who don't.",
            "I told my computer I needed a break, and now it won't stop sending me Kit-Kat ads.",
        ]
        speak(random.choice(jokes))
    else:
        speak(f"You said: {text}")
    return True


def main():
    recognizer = sr.Recognizer()
    try:
        mic = sr.Microphone()
        with mic:
            recognizer.adjust_for_ambient_noise(mic, duration=1)
    except Exception as e:
        print(f"Microphone not usable ({e}).")
        print("Make sure the default input device is selected and you're not in a sandbox.")
        mic = None
    if mic is None:
        print("\nFalling back to typed input mode (type text, then Enter; 'exit' to quit).\n")
        mode = "text"
    else:
        speak("Hello! I'm your voice assistant. How can I help you?")
        mode = "voice"

    if mode == "text":
        print("(Voice mode unavailable, so I'm listening to typed text.)\n")

    while True:
        try:
            if mode == "voice":
                print("Listening...")
                text = recognise(recognizer, mic)
                if text is None:
                    speak("Sorry, I didn't catch that. Could you say that again?")
                    continue
                print(f"You: {text}")
            else:
                text = input("You (type, or 'exit' to quit): ")
                if not text.strip():
                    continue
                print(f"You: {text}")

            if not handle_command(text):
                speak("Goodbye!")
                break
        except KeyboardInterrupt:
            speak("Goodbye!")
            break
        except EOFError:
            break


if __name__ == "__main__":
    main()
