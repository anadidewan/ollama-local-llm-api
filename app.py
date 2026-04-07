from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

OLLAMA_BASE_URL = "http://localhost:11434"

app = FastAPI(title="Local LLM API with Ollama")


class GenerateRequest(BaseModel):
    model: str = "gemma3"
    prompt: str


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    model: str = "gemma3"
    messages: list[ChatMessage]


@app.get("/health")
def health():
    return {"status": "ok", "service": "ollama-local-llm-api"}


@app.get("/models")
def list_models():
    try:
        r = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=30)
        r.raise_for_status()
        return r.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Ollama not reachable: {e}")


@app.post("/generate")
def generate(req: GenerateRequest):
    try:
        r = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json={
                "model": req.model,
                "prompt": req.prompt,
                "stream": False,
            },
            timeout=120,
        )
        r.raise_for_status()
        data = r.json()
        return {
            "model": req.model,
            "response": data.get("response", ""),
            "done": data.get("done", False),
        }
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {e}")


@app.post("/chat")
def chat(req: ChatRequest):
    try:
        r = requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json={
                "model": req.model,
                "messages": [m.model_dump() for m in req.messages],
                "stream": False,
            },
            timeout=120,
        )
        r.raise_for_status()
        data = r.json()
        message = data.get("message", {})
        return {
            "model": req.model,
            "message": message,
            "done": data.get("done", False),
        }
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Chat failed: {e}")