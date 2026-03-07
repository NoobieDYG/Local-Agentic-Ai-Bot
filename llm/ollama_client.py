import requests
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))
from config import OLLAMA_BASE_URL, LLM_MODEL

class OllamaClient:
    def __init__(self):
        self.base_url = OLLAMA_BASE_URL
        self.model = LLM_MODEL

    def generate(self, prompt):

        response = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False,
            }
        )

        if response.status_code != 200:
            raise Exception(f"Ollama HTTP Error: {response.text}")

        data = response.json()

        if "response" not in data:
            raise Exception(f"Ollama generation error: {data}")

        return data["response"]