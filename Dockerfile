FROM python:3.10

# Set working directory inside the container
WORKDIR /app

# Copy backend files
COPY backend/ /app/backend/
COPY backend/requirements.txt /app/backend/requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r /app/backend/requirements.txt

# Expose the port Hugging Face expects
ENV PORT=7860
EXPOSE 7860

# Start the FastAPI app
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "7860"]
