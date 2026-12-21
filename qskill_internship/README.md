# QSkill Internship - Python Development (December 2026)

Task list: "do any 3 of the following" (Slab 1 = 3 beginner tasks, Slab 2 = 4 intermediate tasks).
Per the student's request, both slabs are provided **separately** — all 7 tasks are implemented,
each in its own folder, with a README and run instructions.

## Slab 1 (Beginners) - `slab1/`

| # | Task | Folder | How to run | Verified |
|---|------|--------|-----------|----------|
| 1 | Pandas CSV analysis + Matplotlib (bar, scatter, heatmap) + insights | `slab1/task1_pandas_matplotlib` | `python make_sample_data.py` then `python analysis.py` | Runs clean; 3 PNG charts in `output/` |
| 2 | House-price linear regression | `slab1/task2_linear_regression` | `python make_dataset.py` then `python train_model.py` | Runs clean; R²=0.956 on 20% hold-out; model saved as `house_price_model.joblib` |
| 3 | Matrix Operations Tool (NumPy, interactive CLI) | `slab1/task3_matrix_tool` | `python matrix_tool.py` | add/sub/mul/element-wise/transpose/det/inv all tested with real inputs |

## Slab 2 (Intermediate) - `slab2/`

| # | Task | Folder | How to run | Verified |
|---|------|--------|-----------|----------|
| 4 | Voice-activated assistant (reminders, weather, news, TTS) | `slab2/task4_voice_assistant` | `python assistant.py` | Reminder + typed-input fallback tested; mic needs `pyaudio`; weather uses key-free Open-Meteo |
| 5 | Flask sentiment analysis web app (TextBlob) | `slab2/task5_sentiment_flask` | `python app.py` then open http://127.0.0.1:5000 | Full app tested via test client: positive/negative/neutral all classified correctly, HTML renders |
| 6 | Gemini chat with conversation memory + Google Search grounding | `slab2/task6_gemini_chat` | Set `GEMINI_API_KEY`, then `python chat_with_gemini.py` | Imports & config verified; needs a free key from aistudio.google.com to actually chat |
| 7 | Speech-to-Image (voice/text → image) | `slab2/task7_speech_to_image` | `python speech_to_image.py --demo "<prompt>"` or `--text "<prompt>"` with `HF_TOKEN` | Demo pipeline tested end-to-end (writes `output/speech_image.png`); real generation needs a free Hugging Face token |

## Notes for submission
- Tasks 1, 2, 3 and 5 are fully self-contained: they run offline on this machine and have no external dependencies beyond the installed Python packages.
- Tasks 4 and 7 degrade gracefully when optional hardware/API keys are missing (typed input / labelled placeholder image) so the submission always shows a working pipeline.
- Task 6 only needs a free Gemini API key; the code is complete and tested up to the API call.

### Python packages used
pandas, numpy, matplotlib, scikit-learn, joblib, Flask, TextBlob,
SpeechRecognition, pyttsx3, google-generativeai, requests, Pillow.
