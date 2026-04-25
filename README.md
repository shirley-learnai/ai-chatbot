# AI Chatbot 🤖

A local AI chatbot powered by Ollama with a beautiful web interface.

## Features

- 🤖 Run open-source LLMs locally (Llama, Mistral, Phi, etc.)
- 💬 Chat with a clean, modern web interface
- 🔒 Private - all conversations stay on your machine
- 💰 No API costs - runs entirely offline

## Tech Stack

- **Backend:** FastAPI (Python)
- **Frontend:** HTML/CSS/JavaScript
- **AI:** Ollama (local LLM)

## Quick Start

### 1. Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### 2. Pull a model

```bash
ollama pull llama3.2
# Or try: ollama pull mistral, ollama pull phi3
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn httpx
```

### 4. Run the app

```bash
uvicorn main:app --reload
```

### 5. Open in browser

```
http://localhost:8000
```

## Project Structure

```
ai-chatbot/
├── main.py          # FastAPI backend
├── index.html       # Web interface
├── style.css        # Styling
├── script.js        # Frontend logic
├── requirements.txt # Python dependencies
└── README.md        # This file
```

## Configuration

Edit `main.py` to change:
- `MODEL_NAME` - the Ollama model to use (default: llama3.2)
- `OLLAMA_BASE_URL` - Ollama server URL (default: http://localhost:11434)

## Models

Popular models to try:
- `llama3.2` - Good all-rounder
- `mistral` - Fast and capable
- `phi3` - Smaller, faster
- `codellama` - For coding tasks

To install a model: `ollama pull <model-name>`