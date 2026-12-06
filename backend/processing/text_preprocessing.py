
import re


def clean_text(text):
    """Clean unnecessary spaces and formatting."""
    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_into_chunks(text, chunk_size=150, overlap=30):
    """Split text into word-based chunks with overlap."""
    words = text.split()

    if not words:
        return []

    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks


def process_paper(paper):
    """Clean and chunk one research paper's abstract."""
    abstract = clean_text(paper.get("abstract", ""))

    chunks = split_into_chunks(abstract)

    return {
        "pmid": paper.get("pmid"),
        "title": paper.get("title"),
        "cleaned_abstract": abstract,
        "chunks": chunks
    }


if __name__ == "__main__":
    sample_text = """
    Exercise   improves insulin resistance
    in patients with Type 2 diabetes.
    """

    cleaned = clean_text(sample_text)
    chunks = split_into_chunks(cleaned, chunk_size=5, overlap=2)

    print("Cleaned Text:", cleaned)
    print("\nGenerated Chunks:")

    for index, chunk in enumerate(chunks, start=1):
        print(f"Chunk {index}: {chunk}")
