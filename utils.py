import re
from langdetect import detect
from textblob import TextBlob


def is_valid_email(email):
    return re.match(r"[^@\s]+@[^@\s]+\.[a-zA-Z0-9]+$", email)


def is_valid_phone(phone):
    return re.match(r"\+?\d{10,15}$", phone)


def detect_language(text):
    try:
        return detect(text)
    except:
        return "unknown"


def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"
