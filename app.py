from flask import Flask, render_template, request, jsonify
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from weather import get_weather
from firebase_config import db
from geotext import GeoText

import json
import os
import webbrowser

from threading import Timer

# LOAD ENV
load_dotenv()

# CREATE FLASK APP
app = Flask(__name__)

# LOAD PROMPT
with open("prompt.json", "r") as f:
    prompt_data = json.load(f)

SYSTEM_PROMPT = prompt_data["system_prompt"]

# LOAD GROQ MODEL
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile"
)

# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# CHAT ROUTE
@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]
    lower_message = user_message.lower()

    # GREETING
    if lower_message in ["hi", "hello", "hey", "hey there"]:
        return jsonify({
            "reply": "👋 Hello! Ask me for outfit or styling recommendations."
        })

    # FASHION FILTER
    fashion_keywords = [
        "outfit",
        "dress",
        "fashion",
        "wear",
        "style",
        "look",
        "kurta",
        "kurti",
        "jeans",
        "shirt",
        "wedding",
        "shoe",
        "juttis",
        "color",
        "accessory",
        "jewelry",
        "styling"
    ]

    if not any(word in lower_message for word in fashion_keywords):
        return jsonify({
            "reply": "❌ Ask me for outfit or styling recommendations."
        })

    # DETECT CITY
    places = GeoText(user_message)

    detected_city = None

    if places.cities:
        detected_city = places.cities[0]

    # CHECK FASHION PROMPT
    is_fashion_prompt = any(
        word in lower_message
        for word in fashion_keywords
    )

    # GET WEATHER
    weather = None

    if detected_city and is_fashion_prompt:
        weather = get_weather(detected_city)

    # SMART PROMPT
    final_prompt = f"""
{SYSTEM_PROMPT}

User Message:
{user_message}

Detected City:
{detected_city}

Weather:
{weather}

Rules:

1. Generate outfit suggestions ONLY if user asks for fashion recommendations or styling help.

2. Recommend ONLY:
- Top Wear
- Bottom Wear
- Footwear
- Jewellery
- Rating
- Tip

3. Keep response short.

4. Output STRICTLY in this format:

👕 Top Wear:
👖 Bottom Wear:
👟 Footwear:
💍 Jewellery:
⭐ Rating:
💡 Tip:

5. If user message is not asking for outfit or styling suggestions reply ONLY:
❌ Ask me for outfit or styling recommendations.
"""

    # AI RESPONSE
    response = llm.invoke(final_prompt)

    # STORE DATA
    chat_data = {
        "question": user_message,
        "answer": response.content
    }

    # STORE CITY
    if detected_city:
        chat_data["city"] = detected_city

    # STORE WEATHER
    if weather:
        chat_data["weather"] = weather

    # SAVE TO FIREBASE
    db.child("fashion_chats").push(chat_data)

    # SEND RESPONSE
    return jsonify({
        "reply": response.content
    })


# AUTO OPEN BROWSER
def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")


# RUN APP
if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(debug=True)