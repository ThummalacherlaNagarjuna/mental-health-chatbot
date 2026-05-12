from fastapi import APIRouter
import cv2
from deepface import DeepFace

router = APIRouter()

@router.get("/detect-emotion")
def detect_emotion():

    print("📸 Opening webcam...")

    cap = cv2.VideoCapture(0)

    # important fix
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not cap.isOpened():
        print("❌ Camera not found")
        return {
            "emotion": "camera not found",
            "message": "Please check webcam"
        }

    ret, frame = cap.read()

    cap.release()

    if not ret:
        print("❌ Failed to capture image")
        return {
            "emotion": "capture failed",
            "message": "Could not read webcam frame"
        }

    try:

        result = DeepFace.analyze(
            frame,
            actions=['emotion'],
            enforce_detection=False
        )

        emotion = result[0]['dominant_emotion']

        print("✅ Emotion:", emotion)

        # custom emotional responses
        responses = {
            "happy": "You look happy 😊 What made your day good?",
            "sad": "You seem a little sad 💙 Want to talk about it?",
            "angry": "You look stressed 😔 What happened?",
            "fear": "You seem worried 😟 What's bothering you?",
            "surprise": "You look surprised 😮 What happened?",
            "neutral": "You look calm 😌 How are you feeling today?"
        }

        return {
            "emotion": emotion,
            "message": responses.get(
                emotion,
                "Tell me how you feel."
            )
        }

    except Exception as e:

        print("❌ Emotion error:", str(e))

        return {
            "emotion": "unknown",
            "message": "Emotion detection failed"
        }