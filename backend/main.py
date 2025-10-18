from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from generator import generate_video, get_pipeline
import torch
import os

app = FastAPI(title="Cloud Video Generator")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve React static files
app.mount("/static", StaticFiles(directory="frontend/build/static"), name="static")

class VideoRequest(BaseModel):
    text: str

class VideoResponse(BaseModel):
    video_url: str
    status: str = "success"

@app.get("/")
def read_root():
    return FileResponse("frontend/build/index.html")

@app.get("/{full_path:path}")
def serve_react_app(full_path: str):
    # Serve other React routes
    return FileResponse("frontend/build/index.html")

@app.post("/generate", response_model=VideoResponse)
async def generate_video_endpoint(request: VideoRequest):
    try:
        if not request.text.strip():
            raise HTTPException(status_code=400, detail="Prompt cannot be empty")
        
        if len(request.text) > 200:
            raise HTTPException(status_code=400, detail="Prompt too long")
        
        video_url = generate_video(request.text)
        return VideoResponse(video_url=video_url)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

@app.get("/health")
def health_check():
    return {"status": "healthy", "device": "cuda" if torch.cuda.is_available() else "cpu"}