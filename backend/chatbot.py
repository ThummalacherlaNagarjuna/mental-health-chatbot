import google.generativeai as genai
from fuzzywuzzy import fuzz
from deep_translator import GoogleTranslator
import time

# ===============================
# GEMINI CONFIG
# ===============================
genai.configure(api_key="YOUR_API_KEY")

model = genai.GenerativeModel("gemini-2.0-flash")

print("✅ Gemini AI Loaded")

# ===============================
# DATASET (FALLBACK)
# ===============================
dataset = {
    "stressed": "Take deep breaths, relax your mind 💙",
    "sad": "It's okay to feel sad. You are not alone 💙",
    "anxiety": "Try grounding technique: 5 things you see, 4 you touch...",
    "alone": "You are never truly alone. I'm here with you 💙",
    "depression": "Please talk to someone you trust. You matter 💙"
}

# ===============================
# CRISIS CHECK
# ===============================
def check_crisis(text):
    text = text.lower()
    crisis_words = ["suicide", "kill myself", "want to die", "self harm", "end my life"]
    return any(word in text for word in crisis_words)

# ===============================
# DATASET RESPONSE
# ===============================
def get_dataset_response(user_input):
    user_input = user_input.lower()

    best_match = None
    best_score = 0

    for key in dataset:
        score = fuzz.partial_ratio(user_input, key)
        if score > best_score:
            best_score = score
            best_match = key

    if best_score > 60:
        return dataset[best_match]

    return "I'm here for you 💙 Stay strong."

# ===============================
# TRANSLATION
# ===============================
def translate_text(text, language):
    try:
        if language != "en":
            return GoogleTranslator(source="auto", target=language).translate(text)
        return text
    except:
        return text

# ===============================
# GEMINI RESPONSE (SAFE VERSION)
# ===============================
def get_gemini_response(prompt):
    try:
        response = model.generate_content(prompt)

        if response and hasattr(response, "text"):
            text = response.text.strip()
            if text:
                return text

        return None

    except Exception as e:
        print("Gemini Error:", e)
        return None

# ===============================
# MAIN CHAT FUNCTION (ROBUST)
# ===============================
def get_chatbot_response(user_input: str, language="en", emotion="neutral"):

    print("USER:", user_input)
    print("EMOTION:", emotion)

    # ----------------------------------
    # 1. CRISIS CHECK (HIGHEST PRIORITY)
    # ----------------------------------
    if check_crisis(user_input):
        reply = """
⚠️ I'm really concerned about you 💙

Please talk to someone immediately:
• iCall: 9152987821  
• AASRA: +91-22-27546669  

You are not alone 🙏
"""

        return {
            "user_input": user_input,
            "intent": "crisis",
            "probability": 1.0,
            "response": translate_text(reply, language),
            "is_crisis": True
        }

    # ----------------------------------
    # 2. GEMINI TRY (WITH EMOTION CONTEXT)
    # ----------------------------------
    prompt = f"""
You are Pandora, a mental health assistant.

User message: {user_input}
Detected emotion: {emotion}

Rules:
- Be short and supportive
- Respond emotionally appropriate
- Be kind and human-like
"""

    time.sleep(1)

    gemini_reply = get_gemini_response(prompt)

    if gemini_reply:
        return {
            "user_input": user_input,
            "intent": "ai",
            "probability": 0.95,
            "response": translate_text(gemini_reply, language),
            "is_crisis": False
        }

    # ----------------------------------
    # 3. DATASET FALLBACK (ALWAYS SAFE)
    # ----------------------------------
    dataset_reply = get_dataset_response(user_input)

    return {
        "user_input": user_input,
        "intent": "dataset",
        "probability": 0.6,
        "response": translate_text(dataset_reply, language),
        "is_crisis": False
    }