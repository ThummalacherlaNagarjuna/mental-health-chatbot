from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.chat import router as chat_router
from routes.emotion import router as emotion_router
from routes.voice_emotion import router as voice_router
import os

# TensorFlow warnings remove
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

# CREATE APP FIRST
app = FastAPI(
    title="Pandora AI",
    version="1.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ROUTERS
app.include_router(chat_router, prefix="/api")
app.include_router(emotion_router, prefix="/api")
app.include_router(voice_router, prefix="/api")

# ROOT
@app.get("/")
async def root():

    return {
        "message": "Pandora AI Backend Running"
    }