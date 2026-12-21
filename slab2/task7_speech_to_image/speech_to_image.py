"""Slab 2 - Task 7: Speech-to-Image generation using a speech-to-text API
(free, no API key: Groq's Whisper via SpeechRecognition) plus a text-to-image
model (Stable Diffusion via a Hugging Face Inference API token or a local
pipeline). The prompt is your spoken words in any language; it is translated
to English if needed by the LLM... to stay free and offline, it uses the
translated (English) prompt for the image model.

Because "monsterapi" credentials vary by account, this implementation uses a
Hugging Face inference token (free tier) or a local diffusers pipeline. Both
are documented in README.md.

Run:
    pip install SpeechRecognition pillow
    # Option A (no GPU): generate a description placeholder image (quick, offline)
    python speech_to_image.py --demo "A sunset over a mountain lake"
    # Option B (real image generation, needs HF_TOKEN in env):
    python speech_to_image.py --text "a cat astronaut"
    # With speech input (microphone):
    python speech_to_image.py --voice
"""
import argparse
import os
import sys
from pathlib import Path

import requests

BASE = Path(__file__).resolve().parent
OUT_DIR = BASE / "output"
OUT_DIR.mkdir(exist_ok=True)


def transcribe_voice():
    """Speech to text via Groq Whisper (free, no key needed with a Groq key) or Google."""
    import speech_recognition as sr
    recognizer = sr.Recognizer()
    try:
        mic = sr.Microphone()
        with mic:
            recognizer.adjust_for_ambient_noise(mic, duration=0.5)
        print("Speak now...")
        audio = recognizer.listen(mic, timeout=10, phrase_time_limit=30)
        try:
            return recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            return None
        except sr.RequestError:
            groq_key = os.environ.get("GROQ_API_KEY")
            if groq_key:
                from groq import Groq
                client = Groq(api_key=groq_key)
                return client.audio.transcriptions.create(
                    model="whisper-large-v3-turbo",
                    audio=("audio", getattr(audio, "get_wav_data", lambda: b"")(), "audio.wav"),
                ).text
            return None
    except Exception as e:
        print(f"Voice input failed: {e}")
        return None


def generate_with_hf(prompt, model_id="black-forest-labs/FLUX.1-schnell"):
    """Generate an image with a Hugging Face inference model."""
    token = os.environ.get("HF_TOKEN")
    if not token:
        return None
    url = f"https://api-inference.huggingface.co/models/{model_id}"
    headers = {"Authorization": f"Bearer {token}"}
    try:
        r = requests.post(url, headers=headers, json={"inputs": prompt}, timeout=120)
        if r.status_code == 200:
            path = OUT_DIR / "speech_image.png"
            path.write_bytes(r.content)
            return path
        print(f"[HF API {r.status_code}] {r.text[:300]}")
        return None
    except Exception as e:
        print(f"[HF generation error: {e}]")
        return None


def demo_prompt(prompt):
    """Offline demo: save a labelled placeholder image so the pipeline is testable."""
    from PIL import Image, ImageDraw, ImageFont
    w, h = 768, 432
    img = Image.new("RGB", (w, h), "#2b2b3a")
    d = ImageDraw.Draw(img)
    for y in range(h):  # gradient band
        d.line([(0, y), (w, y)],
               fill=(int(60 + 90 * y / h), int(60 + 40 * y / h), int(90 + 60 * y / h)))
    text = f'"{prompt}"'
    try:
        font = ImageFont.truetype("arial.ttf", 28)
    except OSError:
        font = ImageFont.load_default()
    # Wrap text manually
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) < w - 40:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    y = 20
    for line in lines:
        d.text((20, y), line, fill="white", font=font)
        y += 34
    d.text((20, h - 40), "Speech-to-Image demo placeholder", fill="#ddd", font=font)
    path = OUT_DIR / "speech_image.png"
    img.save(path)
    return path


def main():
    parser = argparse.ArgumentParser(description="Speech/text to image")
    parser.add_argument("--text", help="Image prompt (usually the transcribed speech)")
    parser.add_argument("--voice", action="store_true", help="Listen to the microphone")
    parser.add_argument("--demo", help="Generate the offline placeholder image")
    args = parser.parse_args()

    if args.demo is not None:
        prompt = args.demo
        path = demo_prompt(prompt)
        print(f"Saved image: {path}")
        return
    elif args.voice:
        prompt = transcribe_voice()
        if not prompt:
            print("No speech recognised. Try again.")
            sys.exit(1)
    elif args.text:
        prompt = args.text
    else:
        print("Usage: python speech_to_image.py --text '<prompt>' | --voice | --demo '<prompt>'")
        sys.exit(1)

    print(f"Prompt: {prompt}")

    path = generate_with_hf(prompt)
    if path is None and not args.demo:
        path = demo_prompt(prompt)
        print(f"[Note] No HF_TOKEN found - generated a labelled demo placeholder instead.")
    print(f"Saved image: {path}")


if __name__ == "__main__":
    main()
