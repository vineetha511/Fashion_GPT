

AI Fashion Assistant is a smart web application that recommends outfits based on user input, location, and weather conditions. It uses a powerful Large Language Model (LLaMA 3.3 via Groq API) to generate personalized fashion styling suggestions.

The system detects user intent, extracts city names, fetches weather data, and then generates structured outfit recommendations.

---


- AI-powered fashion chatbot using Groq LLM
-  City detection from user input (GeoText)
-  Weather-based outfit recommendations
-  Structured fashion output (Top wear, Bottom wear, etc.)
-  Stores chat history in Firebase Realtime Database
-  Fast responses using LLaMA 3.3 70B model
-  Auto-opens browser on startup
-  Filters non-fashion queries

---


**Frontend:**
- HTML
- CSS
- JavaScript

**Backend:**
- Flask (Python)

**AI Model:**
- Groq API (LLaMA 3.3 70B)

**Database:**
- Firebase Realtime Database

**Libraries/APIs:**
- LangChain Groq (`ChatGroq`)
- GeoText (location detection)
- dotenv (environment variables)
- Custom Weather API module

---
---



1. User enters a fashion query  
   Example: *"summer outfit in Hyderabad"*

2. System processes input:
   - Detects fashion keywords
   - Extracts city using GeoText

3. Weather is fetched for the detected city

4. AI model generates outfit recommendations using Groq LLM

5. Output is formatted into:
   - 👕 Top Wear  
   - 👖 Bottom Wear  
   - 👟 Footwear  
   - 💍 Jewellery  
   - ⭐ Rating  
   - 💡 Tip  

6. Chat data is stored in Firebase

7. Response is displayed in the frontend UI

---



```
summer outfit in Chennai
```

---


```
👕 Top Wear: Cotton light shirt  
👖 Bottom Wear: Linen pants  
👟 Footwear: White sneakers  
💍 Jewellery: Minimal bracelet  
⭐ Rating: 9/10  
💡 Tip: Wear light breathable fabrics due to hot weather
```

---


Create a `.env` file:

```
GROQ_API_KEY=your_groq_api_key_here
```

---




```
git clone https://github.com/your-username/fashion-ai.git
cd fashion-ai
```


```
pip install flask langchain-groq python-dotenv geotext firebase-admin
```

python app.py
```

http://127.0.0.1:5000/
```



- Smart filtering ensures only fashion-related queries are processed
- Weather + location makes suggestions context-aware
- Firebase stores user interaction history
- Structured output ensures clean UI display
- Lightweight Flask backend for fast execution

---



 Mobile responsive UI
 AI-generated outfit images
 User login system
 Chat history dashboard
 Multi-language support
  Personalized fashion recommendations

---


**Your Name**  
BTech CSE Student  
AI & Full Stack Developer (Beginner Project)

---



- Groq AI for LLM API
- Flask framework
- Firebase for backend storage
- GeoText for location detection
- Open-source weather services

---



This project is built for learning and internship-level demonstration of:
- AI integration in web apps
- Prompt engineering
- Full-stack Python development
- Real-time data handling
```

---

I can also help you:
- :contentReference[oaicite:0]{index=0}
- :contentReference[oaicite:1]{index=1}
- :contentReference[oaicite:2]{index=2}
- :contentReference[oaicite:3]{index=3}
