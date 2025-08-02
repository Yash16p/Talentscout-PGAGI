import os
import re
import requests
from dotenv import load_dotenv
from prompts import generate_tech_questions_prompt
from utils import analyze_sentiment, detect_language

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

END_KEYWORDS = ["exit", "quit", "thank you", "bye"]

# Util function for calling LLaMA3
def ask_llama3(prompt):
    payload = {
        "model": "llama3-70b-8192",
        "messages": [
            {"role": "system", "content": "You are an AI hiring assistant."},
            {"role": "user", "content": prompt}
        ]
    }
    response = requests.post(GROQ_API_URL, headers=HEADERS, json=payload)
    return response.json()["choices"][0]["message"]["content"].strip()

def handle_conversation(user_input):
    from streamlit import session_state as state

    # Detect language and personalize responses
    language = detect_language(user_input)
    sentiment = analyze_sentiment(user_input)

    # Exit keywords
    if any(word in user_input.lower() for word in END_KEYWORDS):
        state.end_convo = True
        return "Thank you for your time. We will get back to you shortly! 👋"

    step = state.step
    data = state.candidate_data

    # Personalized greeting based on sentiment
    if step == "greeting":
        if sentiment == "positive":
            return "Great to hear you're excited! Let's begin. 😊 What's your full name?"
        elif sentiment == "negative":
            return "Hey! Let’s take it one step at a time. What’s your full name?"
        state.step = "name"
        return "Great! Let's begin. Can you please tell me your full name?"

    elif step == "name":
        data["name"] = user_input
        state.step = "email"
        return "Thanks! What's your email address?"

    elif step == "email":
        if re.match(r"[^@\s]+@[^@\s]+\.[a-zA-Z0-9]+$", user_input):
            data["email"] = user_input
            state.step = "phone"
            return "Got it. Can you share your phone number?"
        else:
            return "Hmm, that doesn’t look like a valid email. Please try again."

    elif step == "phone":
        if re.match(r"\+?\d{10,15}$", user_input):
            data["phone"] = user_input
            state.step = "experience"
            return "Thanks! How many years of experience do you have?"
        else:
            return "Please enter a valid phone number."

    elif step == "experience":
        data["experience"] = user_input
        state.step = "position"
        return "Noted. What position are you applying for?"

    elif step == "position":
        data["position"] = user_input
        state.step = "location"
        return "Thanks. What's your current location?"

    elif step == "location":
        data["location"] = user_input
        state.step = "tech_stack"
        return "Great! Please list the technologies you're proficient in (languages, frameworks, tools)."

    elif step == "tech_stack":
        data["tech_stack"] = user_input
        state.step = "questions"
        prompt = generate_tech_questions_prompt(user_input)
        return ask_llama3(prompt)

    elif step == "questions":
        return "Feel free to answer the questions above, or type 'exit' if you're done. 😊"

    elif step == "feedback":
        return "Please rate your experience from 1 to 5."

    return "I'm sorry, I didn't understand that. Can you rephrase?"
