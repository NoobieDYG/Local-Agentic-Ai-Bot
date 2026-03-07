import faiss
import numpy as np
import pickle
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))
from config import FAISS_INDEX_PATH, FAISS_METADATA_PATH

class VectorStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []

    def add(self, embedding, meta):
        self.index.add(np.array([embedding]).astype("float32"))
        self.metadata.append(meta)

    def search(self, embedding, k=6):
        query_vector = np.array([embedding]).astype("float32")

        D, I = self.index.search(query_vector, k)

        results = []

        for distance, idx in zip(D[0], I[0]):
            if idx == -1:
                continue

            meta = self.metadata[idx]

            results.append({
                "text": meta["text"],
                "source": meta["source"],
                "page": meta["page"],
                "score": float(distance)  
            })

        return results

    def save(self):
        faiss.write_index(self.index, FAISS_INDEX_PATH)
        with open(FAISS_METADATA_PATH, "wb") as f:
            pickle.dump(self.metadata, f)

    def load(self):
        self.index = faiss.read_index(FAISS_INDEX_PATH)
        with open(FAISS_METADATA_PATH, "rb") as f:
            self.metadata = pickle.load(f)