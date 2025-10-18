from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from generator import generate_video, get_pipeline
import torch

app = FastAPI(title="Cloud Video Generator")

# Configure CORS for Hugging Face Spaces
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    text: str

class VideoResponse(BaseModel):
    video_url: str
    status: str = "success"

@app.on_event("startup")
async def startup_event():
    # Pre-load model on startup (optional - comment out if causing issues)
    # try:
    #     get_pipeline()
    #     print("Model pre-loaded successfully")
    # except Exception as e:
    #     print(f"Model pre-load failed: {e}")
    pass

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

@app.get("/")
def root():
    return {"message": "Cloud Video Generator API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "device": "cuda" if torch.cuda.is_available() else "cpu"}
