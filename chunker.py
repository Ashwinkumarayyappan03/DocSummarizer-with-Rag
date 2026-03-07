from typing import List

def chunk_text(text: str, chunk_size: int = None, overlap: int = None) -> List[str]:
    
    words = text.split()
    total_words = len(words)

    # Auto decide chunk size based on document length
    if chunk_size is None:
        if total_words < 500:
            # Small doc like resume
            chunk_size = 100
            overlap = 20
        elif total_words < 5000:
            # Medium doc like report
            chunk_size = 300
            overlap = 50
        else:
            # Large doc like book
            chunk_size = 600
            overlap = 100

    print(f"Document has {total_words} words. Using chunk size {chunk_size} with overlap {overlap}")

    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk.strip())
        start += chunk_size - overlap

    print(f"Total chunks created: {len(chunks)}")
    return chunks