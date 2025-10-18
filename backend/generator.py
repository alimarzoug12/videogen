import torch
from diffusers import DiffusionPipeline
import os

# Get token from environment (from Hugging Face Space secret)
token = os.getenv("HUGGINGFACE_TOKEN")

if not token:
    raise ValueError("❌ Missing Hugging Face token! Set HUGGINGFACE_TOKEN as a secret in your Space.")

model_id = "damo-vilab/text-to-video-ms-1.7b"
device = "cuda" if torch.cuda.is_available() else "cpu"

print("🔄 Loading model...")
pipe = DiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16 if device == "cuda" else torch.float32,
    use_auth_token=token
).to(device)
print("✅ Model loaded!")


def generate_video(prompt: str):
    print(f"🎬 Generating video for: {prompt}")
    video_frames = pipe(prompt, num_inference_steps=20).frames

    video_path = "output.mp4"
    pipe.numpy_to_video(video_frames, video_path, fps=8)
    print(f"✅ Saved video: {video_path}")
    return video_path
