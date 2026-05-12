import speech_recognition as sr

# ==========================================
# VOICE TO TEXT MODULE
# ==========================================

def voice_to_text():
    """
    Captures voice from microphone and converts to text
    """

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("🎤 Listening... Speak now!")

            # adjust noise for better accuracy
            recognizer.adjust_for_ambient_noise(source)

            audio = recognizer.listen(source)

        print("⏳ Processing voice...")

        # Convert speech to text
        text = recognizer.recognize_google(audio)

        print("📝 You said:", text)

        return text

    except sr.UnknownValueError:
        print("❌ Could not understand audio")
        return "could not understand"

    except sr.RequestError:
        print("❌ Speech service error")
        return "service error"

    except Exception as e:
        print("❌ Voice Error:", e)
        return "error"