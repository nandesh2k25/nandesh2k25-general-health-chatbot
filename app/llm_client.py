import requests
import os

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"  # or llama3 if you pulled it

def generate_response(prompt: str) -> str:
    """
    Send prompt to local Ollama LLM and return response
    """
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]