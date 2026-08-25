from app.rag.loader import load_pdf
from app.rag.chunker import chunk_documents
from app.rag.embeddings import embed_chunks
from app.rag.retriever import retrieve

pdf_path = "data/documents/LM358 datasheet PDF.pdf"

documents = load_pdf(pdf_path)
chunks = chunk_documents(documents)
embeddings = embed_chunks(chunks)

query = "What is the supply voltage range of the LM358?"

results = retrieve(query, chunks, embeddings, top_k=3)

print("Query:", query)

for i, result in enumerate(results, start=1):
    print(f"\n--- RESULT {i} ---")
    print("Chunk ID:", result["chunk_id"])
    print("Page:", result["page_number"])
    print("Similarity:", round(result["similarity_score"], 4))
    print(result["text"][:500])