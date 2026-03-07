import requests
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))
from config import OLLAMA_BASE_URL, EMBED_MODEL

class OllamaEmbedder:
    def __init__(self):
        self.base_url = OLLAMA_BASE_URL
        self.model = EMBED_MODEL

    def embed(self, text):
        response = requests.post(
            f"{self.base_url}/api/embeddings",
            json={
                "model": self.model,
                "prompt": text
            }
        )
        return response.json()["embedding"]