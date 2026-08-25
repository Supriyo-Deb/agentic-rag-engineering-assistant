import numpy as np

from app.rag.embeddings import embed_query


def retrieve(query, chunks, embeddings, top_k=3):
	"""Return the chunks most similar to a user query."""
	query_embedding = np.asarray(embed_query(query))
	chunk_embeddings = np.asarray(embeddings)

	# Cosine similarity compares vector direction, so similar meanings score higher.
	query_norm = np.linalg.norm(query_embedding)
	chunk_norms = np.linalg.norm(chunk_embeddings, axis=1)
	denominator = query_norm * chunk_norms

	# Avoid division by zero if an embedding has no length.
	similarities = np.divide(
		chunk_embeddings @ query_embedding,
		denominator,
		out=np.zeros_like(chunk_norms, dtype=float),
		where=denominator != 0,
	)

	best_indexes = np.argsort(similarities)[::-1][:top_k]
	return [
		{
			"chunk_id": chunks[index]["chunk_id"],
			"page_number": chunks[index]["page_number"],
			"text": chunks[index]["text"],
			"similarity_score": float(similarities[index]),
		}
		for index in best_indexes
	]