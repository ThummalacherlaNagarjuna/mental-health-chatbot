from fastapi import APIRouter
from pydantic import BaseModel
import random

router = APIRouter()

class VoiceRequest(BaseModel):
    text: str

@router.post("/voice-emotion")

async def detect_voice_emotion(data: VoiceRequest):

    text = data.text.lower()

    sad_words = [
        "sad",
        "cry",
        "depressed",
        "alone",
        "stress",
        "fear",
        "afraid"
    ]

    happy_words = [
        "happy",
        "good",
        "great",
        "awesome",
        "fine"
    ]

    angry_words = [
        "angry",
        "hate",
        "mad",
        "frustrated"
    ]

    emotion = "neutral"

    if any(word in text for word in sad_words):
        emotion = "sad"

    elif any(word in text for word in happy_words):
        emotion = "happy"

    elif any(word in text for word in angry_words):
        emotion = "angry"

    responses = {
        "sad":
        "Your voice sounds emotionally heavy. You can share openly with me.",

        "happy":
        "Your voice sounds positive and calm today.",

        "angry":
        "I can sense frustration in your voice. Let's talk calmly.",

        "neutral":
        "I am listening carefully. Tell me more."
    }

    return {
        "emotion": emotion,
        "response": responses[emotion]
    }