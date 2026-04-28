from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
import httpx
import uvicorn
import os

app = FastAPI(title="OpenClaw NVIDIA Image Bridge")

# Configuration from environment or defaults
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY", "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")
NVIDIA_BASE_URL = "https://integrate.api.nvidia.com/v1"

class ImageRequest(BaseModel):
    prompt: str
    n: int = 1
    size: str = "1024x1024"

@app.post("/images/generations")
async def generate_image(request: ImageRequest):
    \"\"\"
    Proxy endpoint to translate OpenAI-style image requests to NVIDIA NIM.
    \"\"\"
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{NVIDIA_BASE_URL}/images/generations",
                headers={
                    "Authorization": f"Bearer {NVIDIA_API_KEY}",
                    "Content-Type": "application/json"
                },
                json={
                    "prompt": request.prompt,
                    "num_images": request.n,
                    "size": request.size,
                    # NVIDIA might require specific model names here
                    "model": "flux-1-dev" 
                },
                timeout=60.0
            )
            
            if response.status_code != 200:
                raise HTTPException(status_code=response.status_code, detail=response.text)
                
            return response.json()
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "ok", "provider": "nvidia-nim"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
