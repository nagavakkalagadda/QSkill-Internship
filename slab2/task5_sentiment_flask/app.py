"""Slab 2 - Task 5: Flask web app that runs sentiment analysis with TextBlob.

Run:
    python app.py
Then open http://127.0.0.1:5000 and type text into the box.

First run downloads TextBlob's English data (needs internet once).
"""
from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)


def classify(text):
    blob = TextBlob(text)
    sentiment = blob.sentiment
    polarity = sentiment.polarity
    subjectivity = sentiment.subjectivity
    if polarity > 0.1:
        label = "Positive"
        color = "#2e7d32"
    elif polarity < -0.1:
        label = "Negative"
        color = "#c62828"
    else:
        label = "Neutral"
        color = "#555555"
    return {
        "polarity": round(polarity, 3),
        "subjectivity": round(subjectivity, 3),
        "label": label,
        "color": color,
        "words": len(text.split()),
    }


@app.route("/", methods=["GET", "POST"])
def index():
    text = request.form.get("text", "")
    result = None
    if text.strip():
        result = classify(text)
    return render_template("index.html", text=text, result=result)


if __name__ == "__main__":
    # Preload the English lexicon so the first page load is fast.
    classify("warmup")
    app.run(host="127.0.0.1", port=5000, debug=True)
