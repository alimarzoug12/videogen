import torch
from diffusers import DiffusionPipeline
import os
import base64
import tempfile

# Use a faster, smaller model
model_id = "cerspense/zeroscope_v2_576w"

device = "cuda" if torch.cuda.is_available() else "cpu"

def load_model():
    print("Loading model...")
    pipe = DiffusionPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.float16,
        cache_dir="/tmp/model_cache"
    )
    pipe = pipe.to(device)
    pipe.enable_attention_slicing()
    print("Model loaded!")
    return pipe

pipe = load_model()

def generate_video(prompt: str):
    print(f"Generating video for: {prompt}")
    
    video_frames = pipe(
        prompt, 
        num_inference_steps=20,
        height=320,
        width=576
    ).frames
    
    with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as temp_file:
        temp_path = temp_file.name
    
    pipe.numpy_to_video(video_frames, temp_path, fps=8)
    
    with open(temp_path, "rb") as f:
        video_data = f.read()
    
    os.unlink(temp_path)
    
    video_base64 = base64.b64encode(video_data).decode('utf-8')
    video_url = f"data:video/mp4;base64,{video_base64}"
    
    print("Video generated and encoded!")
    return video_url
