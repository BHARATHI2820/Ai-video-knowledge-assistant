from src.vector_store import retrieve_context

question = input("Ask a Question: ")

results = retrieve_context(question)

print("\nRetrieved Chunks:\n")

for idx, doc in enumerate(results, start=1):
    print(f"\n--- Chunk {idx} ---")
    print(doc.page_content[:500])