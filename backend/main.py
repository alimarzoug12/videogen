from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from generator import generate_video

app = FastAPI()

# Allow all origins (so your React frontend or Space UI can connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    text: str

@app.post("/generate")
async def generate_video_endpoint(request: VideoRequest):
    video_url = generate_video(request.text)
    return {"video_url": video_url}

@app.get("/")
def root():
    return {"message": "🚀 FastAPI Video Generator is running!"}