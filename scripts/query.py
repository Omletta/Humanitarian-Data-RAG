from rag.retrieval.retriever import Retriever
from rag.generation.llm import DummyLLM

def main():
    retriever = Retriever()
    llm = DummyLLM()

    while True:
        question = input("\nAsk: ")
        if question.lower() in ["quit", "exit"]:
            break

        chunks, metas = retriever.retrieve(question, k=3)

        context = "\n\n".join(chunks)

        prompt = f"""Answer the question using ONLY the context below.

Context:
{context}

Question:
{question}

Answer:
"""

        answer = llm.generate(prompt)

        print("\n--- Retrieved Chunks ---")
        for c, m in zip(chunks, metas):
            print(f"[{m}]  {c[:300]}...\n")

        print("\n--- LLM Answer ---")
        print(answer)

if __name__ == "__main__":
    main()
