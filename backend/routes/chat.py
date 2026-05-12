from fastapi import APIRouter
from pydantic import BaseModel
from chatbot import get_chatbot_response

router = APIRouter()

# ===============================
# REQUEST MODEL
# ===============================
class ChatRequest(BaseModel):
    message: str
    language: str = "en"
    emotion: str = "neutral"   

# ===============================
# RESPONSE MODEL
# ===============================
class ChatResponse(BaseModel):
    user_input: str
    intent: str
    probability: float
    response: str
    is_crisis: bool

# ===============================
# CHAT ENDPOINT
# ===============================
@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    # 👉 send emotion also to chatbot
    result = get_chatbot_response(
        request.message,
        request.language,
        request.emotion
    )

    # safety check
    if not isinstance(result, dict) or "response" not in result:
        return ChatResponse(
            user_input=request.message,
            intent="error",
            probability=0.0,
            response="I'm here for you 💙 Please try again.",
            is_crisis=False
        )

    return ChatResponse(**result)

# ===============================
# HEALTH CHECK
# ===============================
@router.get("/health")
async def health():
    return {
        "status": "ok",
        "message": "Chatbot API is running! 🚀"
    }