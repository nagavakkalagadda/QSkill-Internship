# QSkill Internship - Python Development (December 2026)

Task list: "do any 3 of the following."
- Slab 1 [Beginners] → 3 tasks
- Slab 2 [Intermediate] → 4 tasks

## Slab 1 (Beginners)

| # | Task | How to Run |
|---|------|-----------|
| 1 | Pandas CSV analysis + Matplotlib (bar, scatter, heatmap) + insights | `python slab1/task1_pandas_matplotlib/make_sample_data.py` then `python slab1/task1_pandas_matplotlib/analysis.py` |
| 2 | House-price linear regression (Lasso/Ridge) | `python slab1/task2_linear_regression/make_dataset.py` then `python slab1/task2_linear_regression/train_model.py` |
| 3 | NumPy Matrix Operations Tool (add/sub/mul/transpose/det/inv) | `python slab1/task3_matrix_tool/matrix_tool.py` |

## Slab 2 (Intermediate)

| # | Task | How to Run |
|---|------|-----------|
| 4 | Voice-activated assistant (reminders, weather, news, TTS) | `python slab2/task4_voice_assistant/assistant.py` (typed fallback if mic unavailable) |
| 5 | Flask sentiment analysis web app (TextBlob) | `python slab2/task5_sentiment_flask/app.py` then open http://127.0.0.1:5000 |
| 6 | Gemini chat with memory + Google Search grounding | Set `GEMINI_API_KEY`, then `python slab2/task6_gemini_chat/chat_with_gemini.py` |
| 7 | Speech-to-Image generation | `python slab2/task7_speech_to_image/speech_to_image.py --demo "<prompt>"` |

## Notes

- Tasks 1–3, 5 run offline (no API keys needed after package install).
- Task 6 only needs a free Gemini API key (get it at https://aistudio.google.com/).
- Task 7 generates a labelled demo image offline; real generation needs `HF_TOKEN`.
- Task 4 needs `pyaudio` for live mic; typed fallback always works.

## Python packages used

`pandas`, `numpy`, `matplotlib`, `scikit-learn`, `joblib`, `Flask`, `TextBlob`,
`SpeechRecognition`, `pyttsx3`, `google-generativeai`, `requests`, `Pillow`, `groq`.

## Files included

- `slab1/` – 3 beginner tasks (data + scripts + output images)
- `slab2/` – 4 intermediate tasks (scripts + templates)
- `README.md` – this file
