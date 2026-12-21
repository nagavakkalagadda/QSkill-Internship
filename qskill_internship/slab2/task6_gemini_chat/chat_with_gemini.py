"""Slab 2 - Task 6: Google Gemini chat with conversation memory + real-time data.

Run:
    export GEMINI_API_KEY=...   (Windows PowerShell: $env:GEMINI_API_KEY="...")
    python chat_with_gemini.py

Get a free key at https://aistudio.google.com/apikey

Features:
  - Remembers the whole conversation (rolling last N messages).
  - Real-time queries (Bitcoin price, weather in a city) via Google Search
    grounding, enabled by default.
"""
import os
import sys

import google.generativeai as genai

MAX_HISTORY = 12


def build_history(messages):
    """Map plain-role messages into the model's role format."""
    history = []
    for role, content in messages:
        history.append({"role": role, "parts": [{"text": content}]})
    return history[-MAX_HISTORY:]


def configure():
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        print("GEMINI_API_KEY is not set.")
        print('  Windows PowerShell: $env:GEMINI_API_KEY = "your-key"')
        sys.exit(1)
    genai.configure(api_key=key)
    return genai


def main():
    genai = configure()
    system_prompt = (
        "You are a helpful personal assistant. Keep replies short and friendly. "
        "If the user asks about current facts (prices, weather), use the search tool."
    )

    tools = []
    if os.environ.get("DISABLE_SEARCH", "0") != "1":
        try:
            tools = [{"google_search": {}}]
        except Exception:
            print("Google search tool unavailable; continuing without live data.")
            tools = []

    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        tools=tools,
        system_instruction=system_prompt,
    )
    history = []
    print("Gemini assistant (memory enabled). Type 'exit' to quit.\n")

    try:
        chat = model.start_chat(history=build_history(history), enable_automatic_function_calling=True)
    except Exception:
        chat = model.start_chat(history=build_history(history))

    while True:
        try:
            user = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if not user:
            continue
        if user.lower() in ("exit", "quit"):
            print("Goodbye!")
            break

        # Append to history for real memory across turns.
        history.append(("user", user))
        try:
            reply = chat.send_message(user)
            answer = reply.text or "(no text returned)"
        except Exception as e:
            print(f"[model error: {e}]")
            continue

        print(f"Gemini: {answer}")
        history.append(("model", answer))


if __name__ == "__main__":
    main()
