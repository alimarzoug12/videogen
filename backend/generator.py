import torch
from diffusers import DiffusionPipeline
import os
import io
import base64
from huggingface_hub import snapshot_download

# Use a faster, smaller model
model_id = "cerspense/zeroscope_v2_576w"  # Faster and smaller
# Or: "damo-vilab/text-to-video-ms-1.7b" for better quality but slower

device = "cuda" if torch.cuda.is_available() else "cpu"

# Load model (cache it to avoid reloading)
def load_model():
    print("🔄 Loading model...")
    pipe = DiffusionPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.float16,
        cache_dir="/tmp/model_cache"
    )
    pipe = pipe.to(device)
    pipe.enable_attention_slicing()  # Reduce memory usage
    print("✅ Model loaded!")
    return pipe

pipe = load_model()

def generate_video(prompt: str):
    print(f"🎬 Generating video for: {prompt}")
    
    # Generate video with optimized settings
    video_frames = pipe(
        prompt, 
        num_inference_steps=20,  # Reduced for speed
        height=320,              # Smaller resolution for speed
        width=576
    ).frames
    
    # Convert to base64 for direct browser display (no storage needed)
    import tempfile
    with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as temp_file:
        temp_path = temp_file.name
    
    # Save to temporary file
    pipe.numpy_to_video(video_frames, temp_path, fps=8)
    
    # Read and encode as base64
    with open(temp_path, "rb") as f:
        video_data = f.read()
    
    # Clean up temporary file
    os.unlink(temp_path)
    
    # Convert to base64 for direct browser display
    video_base64 = base64.b64encode(video_data).decode('utf-8')
    video_url = f"data:video/mp4;base64,{video_base64}"
    
    print("✅ Video generated and encoded!")
    return video_url