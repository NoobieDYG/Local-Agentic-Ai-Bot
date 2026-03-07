import os

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"   
)
LLM_MODEL = "qwen2.5:7b-instruct"
EMBED_MODEL = "bge-m3:latest"

FAISS_INDEX_PATH = "data/faiss_index/index.bin"
FAISS_METADATA_PATH = "data/faiss_index/metadata.pkl"

PDF_FOLDER = "data/pdfs"