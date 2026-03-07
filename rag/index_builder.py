import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))
from config import PDF_FOLDER
from rag.pdf_loader import extract_text_from_pdf
from rag.chunker import chunk_text
from rag.ollama_embedder import OllamaEmbedder
from rag.vector_store import VectorStore

def build_index():
    print("Building index...")
    embedder = OllamaEmbedder()
    vector_store = VectorStore(dim=1024)  

    for file in os.listdir(PDF_FOLDER):
        if file.endswith(".pdf"):
            path = os.path.join(PDF_FOLDER, file)
            pages = extract_text_from_pdf(path)
            print(f"Processing {file} with {len(pages)} pages...")
            for page in pages:
                chunks = chunk_text(page["text"])

                for chunk in chunks:
                    if not chunk or len(chunk.strip())<20:
                        continue
                    try:
                        embedding = embedder.embed(chunk)
                    except Exception as e:
                        print(f"Error embedding chunk: {e}")
                        continue
                    vector_store.add(
                        embedding,
                        {
                            "text": chunk,
                            "source": file,
                            "page": page["page"]
                        }
                    )

    vector_store.save()
    print("Index built successfully!")

if __name__ == "__main__":
    build_index()