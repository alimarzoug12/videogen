import React, { useState } from "react";

export default function VideoGenerator() {
  const [prompt, setPrompt] = useState("");
  const [videoUrl, setVideoUrl] = useState("");
  const [loading, setLoading] = useState(false);

const handleGenerate = async () => {
  setLoading(true);
  const response = await fetch("http://localhost:8000/generate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: prompt }), // key matches backend
  });
  const data = await response.json();
  setVideoUrl(data.video_url);
  setLoading(false);
};


  return (
    <div style={{ textAlign: "center", padding: "20px" }}>
      <h2>🎬 AI Video Generator</h2>
      <input
        type="text"
        placeholder="Enter your prompt..."
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
        style={{ width: "60%", padding: "10px" }}
      />
      <button
        onClick={handleGenerate}
        style={{ marginLeft: "10px", padding: "10px 20px" }}
      >
        Generate
      </button>

      {loading && <p>Generating video... please wait ⏳</p>}

      {videoUrl && (
        <div style={{ marginTop: "20px" }}>
          <video src={videoUrl} controls width="600" />
        </div>
      )}
    </div>
  );
}
