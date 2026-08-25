def chunk_documents(documents, chunk_size=1000, chunk_overlap=200):
	"""Split page documents into overlapping character-based chunks."""
	if chunk_size <= 0:
		raise ValueError("chunk_size must be greater than 0")
	if chunk_overlap < 0 or chunk_overlap >= chunk_size:
		raise ValueError("chunk_overlap must be between 0 and chunk_size - 1")

	chunks = []
	chunk_id = 1
	step = chunk_size - chunk_overlap

	for document in documents:
		text = document.get("text", "")

		# Ignore pages that have no usable text.
		if not text or not text.strip():
			continue

		# Move forward by less than chunk_size to create overlap.
		for start in range(0, len(text), step):
			chunk_text = text[start:start + chunk_size]
			chunks.append({
				"chunk_id": chunk_id,
				"page_number": document["page_number"],
				"text": chunk_text,
			})
			chunk_id += 1

			if start + chunk_size >= len(text):
				break

	return chunks
