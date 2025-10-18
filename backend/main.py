from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from generator import generate_video
import logging

app = FastAPI(title="Cloud Video Generator")

# Configure CORS for Hugging Face Spaces
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your Space URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    text: str

class VideoResponse(BaseModel):
    video_url: str
    status: str = "success"

@app.post("/generate", response_model=VideoResponse)
async def generate_video_endpoint(request: VideoRequest):
    try:
        if not request.text.strip():
            raise HTTPException(status_code=400, detail="Prompt cannot be empty")
        
        # Limit prompt length for performance
        if len(request.text) > 200:
            raise HTTPException(status_code=400, detail="Prompt too long")
        
        video_url = generate_video(request.text)
        return VideoResponse(video_url=video_url)
    
    except Exception as e:
        logging.error(f"Generation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

@app.get("/")
def root():
    return {"message": "🚀 Cloud Video Generator API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "device": "cuda" if torch.cuda.is_available() else "cpu"}