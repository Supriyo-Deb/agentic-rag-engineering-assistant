from pypdf import PdfReader


def load_pdf(file_path):
    # Open the PDF and read its pages.
    reader = PdfReader(file_path)
    documents = []

    # Extract text from each page separately.
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        # Skip pages with no usable text.
        if not text or not text.strip():
            continue

        documents.append({
            "page_number": page_number,
            "text": text,
        })
 
    return documents
