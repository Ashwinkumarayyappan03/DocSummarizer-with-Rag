from typing import List
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# Load the sentence transformer model once globally
# This model converts text into 384-dimension embeddings
# It runs fully offline after first download
EMBED_MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def build_index(chunks: List[str]) -> faiss.IndexFlatL2:
    """
    Takes all text chunks and builds a FAISS index.

    Steps:
    1. Convert each chunk into a 384-dim embedding vector
    2. Stack all vectors into a numpy array
    3. Create a FAISS flat L2 index
    4. Add all vectors to the index

    Returns:
        A FAISS index that can be searched by similarity
    """
    print(f"Building FAISS index for {len(chunks)} chunks...")

    # Convert all chunks to embedding vectors
    embeddings = EMBED_MODEL.encode(chunks, show_progress_bar=True)
    embeddings = np.array(embeddings).astype("float32")

    # Dimension of each embedding vector (384 for MiniLM)
    dimension = embeddings.shape[1]

    # Create a flat FAISS index using L2 (Euclidean) distance
    index = faiss.IndexFlatL2(dimension)

    # Add all embeddings to the index
    index.add(embeddings)
    print(f"FAISS index built. Total vectors: {index.ntotal}")

    return index


def search_index(index: faiss.IndexFlatL2, chunks: List[str], query: str, top_k: int = 5) -> List[str]:
    """
    Converts query to embedding, searches FAISS for most similar chunks.

    Steps:
    1. Convert the query string to a 384-dim embedding
    2. Search the FAISS index for top_k nearest neighbors
    3. Return the corresponding original text chunks

    Args:
        index: The FAISS index built from document chunks
        chunks: Original text chunks list (to retrieve text from)
        query: The user's question string
        top_k: Number of most relevant chunks to return

    Returns:
        List of top_k most relevant text chunks
    """
    # Convert query to embedding
    query_embedding = EMBED_MODEL.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")

    # Search the FAISS index
    # D = distances, I = indices of nearest neighbors
    distances, indices = index.search(query_embedding, top_k)

    # Retrieve the actual text chunks
    relevant_chunks = [chunks[i] for i in indices[0] if i < len(chunks)]
    return relevant_chunks
