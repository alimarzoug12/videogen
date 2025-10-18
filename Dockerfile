# Use Python base image
FROM python:3.10

# Set working directory
WORKDIR /app

# Copy requirements first (for better caching)
COPY requirements.txt /app/requirements.txt

# Install dependencies
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy the entire backend folder
COPY backend /app/backend

# Set working directory to backend
WORKDIR /app/backend

# Expose port (important for Hugging Face Spaces)
EXPOSE 7860

# Run FastAPI app with Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]