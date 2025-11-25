from rag.config import DATA_RAW, CHUNK_SIZE, CHUNK_OVERLAP
from rag.ingestion.loaders import load_all_from_folder
from rag.ingestion.chunking import sentence_chunk
from rag.embeddings.embedder import Embedder
from rag.vectordb.chroma_store import ChromaStore
from rag.config import EMBEDDING_MODEL

def main():
    docs = load_all_from_folder(DATA_RAW)

    embedder = Embedder(EMBEDDING_MODEL)
    store = ChromaStore()

    for doc_id, text in docs:
        print(f"Processing {doc_id}...")
        chunks = sentence_chunk(text, max_chars=CHUNK_SIZE, overlap=CHUNK_OVERLAP)
        print(f"[DEBUG] Chunks for {doc_id}: {len(chunks)}")
        embeddings = embedder.encode(chunks)
        print(f"[DEBUG] Embeddings created: {len(embeddings)}")
        store.add(doc_id, chunks, embeddings)

    print("Ingestion complete!")

if __name__ == "__main__":
    main()
