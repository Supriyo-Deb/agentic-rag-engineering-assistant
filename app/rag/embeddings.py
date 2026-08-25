from sentence_transformers import SentenceTransformer


# Load the model once when this module is imported.
model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_chunks(chunks):
	"""Generate embeddings for all document chunks in one batch."""
	chunk_texts = [chunk["text"] for chunk in chunks]
	return model.encode(chunk_texts)


def embed_query(query):
	"""Generate an embedding for one user question."""
	return model.encode(query)
