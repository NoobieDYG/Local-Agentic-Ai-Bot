from llm.ollama_client import OllamaClient
from rag.ollama_embedder import OllamaEmbedder
from rag.vector_store import VectorStore
from telegram_tool import send_telgram_message
class Agent:
    def __init__(self):
        self.llm = OllamaClient()
        self.embedder = OllamaEmbedder()
        self.vector_store = VectorStore(dim=1024)
        self.vector_store.load()

    def run(self, user_input):
        query_embedding = self.embedder.embed(user_input)
        results = self.vector_store.search(query_embedding,k=6)
        results = sorted(results, key=lambda x: x["score"])
        results = results[:3]
        
        context = ""
        for r in results:
            context += f"\nSource: {r['source']} Page: {r['page']}\n{r['text']}\n"
        
        prompt = f"""
You are an Islamic research assistant.

You must answer ONLY using the provided context.

Rules:
- Do not use outside knowledge.
- Do not invent references.
- Only use information present in the context.
- You may paraphrase and summarize.
- Every statement must be supported by the context.
- You must include citation in format:
  [source: filename, page: X]


If no relevant information exists in the context, say:
"The answer was not found in the provided sources."

Context:
{context}

Question:
{user_input}

Answer:
"""
        response=self.llm.generate(prompt)
       
        send_telgram_message(response)
        return response