# OpenClaw NVIDIA Image Bridge 🚀

A lightweight proxy server that allows OpenClaw to use NVIDIA NIM (Inference Microservices) for high-quality image generation by translating OpenAI-compatible requests to NVIDIA's API.

## 🌟 Features
- **Seamless Integration**: Makes NVIDIA NIM look like a standard OpenAI image provider to OpenClaw.
- **High Performance**: Built with FastAPI and httpx for asynchronous, non-blocking requests.
- **Easy Setup**: Get it running in seconds with a single command.

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/openclaw-nvidia-image-bridge.git
   cd openclaw-nvidia-image-bridge
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the bridge**:
   ```bash
   export NVIDIA_API_KEY="your_nvidia_api_key"
   python src/main.py
   ```

## ⚙️ OpenClaw Configuration

Once the bridge is running on `http://localhost:8000`, add the following to your `openclaw.json`:

```json5
{
  "models": {
    "providers": {
      "nvidia-images": {
        "baseUrl": "http://localhost:8000",
        "apiKey": "anything", // The bridge uses the environment variable
        "api": "openai",
        "models": [
          {
            "id": "nvidia/flux-1-dev",
            "name": "NVIDIA Flux.1 Dev"
          }
        ]
      }
    }
  }
}
```

## 🤝 Contributing
Contributions are welcome! Feel free to open an issue or submit a pull request to add more NVIDIA NIM models or improve the translation logic.

## 📜 License
MIT
