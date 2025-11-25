from rag.embeddings.embedder import Embedder
from rag.vectordb.chroma_store import ChromaStore
from rag.config import EMBEDDING_MODEL

class Retriever:
    def __init__(self):
        self.embedder = Embedder(EMBEDDING_MODEL)
        self.db = ChromaStore()

    def retrieve(self, question, k=8):
        q_emb = self.embedder.encode([question])[0]
        return self.db.search(q_emb, k=k)
