"""
AI Chatbot - FastAPI Backend
Connects to local Ollama LLM
"""

from fastapi import FastAPI, WebSocket
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import httpx
import os

app = FastAPI()

# Configuration
MODEL_NAME = os.getenv("MODEL_NAME", "llama3.2")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

class ChatRequest(BaseModel):
    message: str
    system: str | None = None

@app.get("/")
async def get_index():
    return FileResponse("index.html")

@app.get("/api/models")
async def list_models():
    """List available Ollama models"""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{OLLAMA_BASE_URL}/api/tags")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}

@app.post("/api/chat")
async def chat(request: ChatRequest):
    """Send message to Ollama and get response"""
    async with httpx.AsyncClient(timeout=120.0) as client:
        try:
            # Build messages array
            messages = []
            if request.system:
                messages.append({"role": "system", "content": request.system})
            messages.append({"role": "user", "content": request.message})
            
            payload = {
                "model": MODEL_NAME,
                "messages": messages,
                "stream": False
            }
            
            response = await client.post(
                f"{OLLAMA_BASE_URL}/api/chat",
                json=payload
            )
            response.raise_for_status()
            result = response.json()
            return {"response": result["message"]["content"]}
        except Exception as e:
            return {"error": str(e)}

@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """WebSocket for streaming responses"""
    await websocket.accept()
    try:
        data = await websocket.receive_json()
        message = data.get("message", "")
        system = data.get("system")
        
        async with httpx.AsyncClient(timeout=120.0) as client:
            messages = []
            if system:
                messages.append({"role": "system", "content": system})
            messages.append({"role": "user", "content": message})
            
            async with client.stream(
                "POST",
                f"{OLLAMA_BASE_URL}/api/chat",
                json={"model": MODEL_NAME, "messages": messages, "stream": True}
            ) as response:
                async for line in response.aiter_lines():
                    if line:
                        import json
                        try:
                            chunk = json.loads(line)
                            if "message" in chunk and "content" in chunk["message"]:
                                await websocket.send_text(chunk["message"]["content"])
                        except json.JSONDecodeError:
                            continue
    except Exception as e:
        await websocket.send_text(f"Error: {str(e)}")
    finally:
        await websocket.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)