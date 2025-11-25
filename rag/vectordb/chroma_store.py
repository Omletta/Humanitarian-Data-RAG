import chromadb
from rag.config import CHROMA_COLLECTION

class ChromaStore:
    def __init__(self):
        # This uses the NEW Chroma client (persistent, recommended)
        self.client = chromadb.PersistentClient(path="chroma_storage")

        # Create or load the collection
        self.collection = self.client.get_or_create_collection(
            CHROMA_COLLECTION,
            metadata={"hnsw:space": "cosine"}  # cosine similarity
        )

    def add(self, doc_id, chunks, embeddings):
        ids = [f"{doc_id}_{i}" for i in range(len(chunks))]
        metadata = [{"source": doc_id, "chunk": i} for i in range(len(chunks))]

        self.collection.add(
            ids=ids,
            documents=chunks,
            metadatas=metadata,
            embeddings=embeddings
        )

    def search(self, query_embedding, k=5):
        result = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k
        )
        return result["documents"][0], result["metadatas"][0]
