import React, { useState } from "react";

export default function VideoGenerator() {
  const [prompt, setPrompt] = useState("");
  const [videoUrl, setVideoUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleGenerate = async () => {
    if (!prompt.trim()) {
      setError("Please enter a prompt");
      return;
    }

    setLoading(true);
    setError("");
    setVideoUrl("");

    try {
      // Use relative URL for Hugging Face Space
      const response = await fetch("/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: prompt }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Generation failed");
      }

      const data = await response.json();
      setVideoUrl(data.video_url);
    } catch (err) {
      setError(err.message);
      console.error("Generation error:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ textAlign: "center", padding: "20px", maxWidth: "800px", margin: "0 auto" }}>
      <h2>🎬 Cloud AI Video Generator</h2>
      <p>Generate videos instantly in the cloud - no storage used!</p>
      
      <div style={{ marginBottom: "20px" }}>
        <input
          type="text"
          placeholder="Describe your video... (e.g., 'A cat dancing in space')"
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          style={{ 
            width: "70%", 
            padding: "12px", 
            fontSize: "16px",
            border: "2px solid #ddd",
            borderRadius: "8px"
          }}
          onKeyPress={(e) => e.key === 'Enter' && handleGenerate()}
        />
        <button
          onClick={handleGenerate}
          disabled={loading}
          style={{ 
            marginLeft: "10px", 
            padding: "12px 24px", 
            fontSize: "16px",
            backgroundColor: loading ? "#ccc" : "#007bff",
            color: "white",
            border: "none",
            borderRadius: "8px",
            cursor: loading ? "not-allowed" : "pointer"
          }}
        >
          {loading ? "⏳ Generating..." : "🎬 Generate Video"}
        </button>
      </div>

      {error && (
        <div style={{ color: "red", margin: "10px 0" }}>
          ❌ {error}
        </div>
      )}

      {loading && (
        <div style={{ margin: "20px 0" }}>
          <p>⚡ Generating your video in the cloud...</p>
          <p><small>This may take 30-60 seconds</small></p>
        </div>
      )}

      {videoUrl && (
        <div style={{ marginTop: "30px" }}>
          <h3>🎥 Your Generated Video</h3>
          <video 
            src={videoUrl} 
            controls 
            style={{ 
              maxWidth: "100%", 
              borderRadius: "8px",
              boxShadow: "0 4px 12px rgba(0,0,0,0.1)"
            }}
            autoPlay
            loop
            muted
          />
          <div style={{ marginTop: "10px" }}>
            <button
              onClick={() => setVideoUrl("")}
              style={{ 
                padding: "8px 16px",
                backgroundColor: "#6c757d",
                color: "white",
                border: "none",
                borderRadius: "4px",
                cursor: "pointer"
              }}
            >
              Generate New Video
            </button>
          </div>
        </div>
      )}
    </div>
  );
}