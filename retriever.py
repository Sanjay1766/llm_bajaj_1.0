import numpy as np
import pickle
from typing import List, Tuple
import os
from sentence_transformers import SentenceTransformer

# Load the embedding model
print("📦 Loading embedding model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# Load stored document embeddings
print("📂 Loading document embeddings...")
with open("embeddings.pkl", "rb") as f:
    document_chunks: List[Tuple[str, np.ndarray]] = pickle.load(f)

# Compute cosine similarity
def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

# ✅ Primary function to use in query_parser.py
def retrieve_relevant_text(query: str, k: int = 1) -> str:
    query_emb = model.encode(query)
    similarities = []

    for chunk_text, chunk_emb in document_chunks:
        score = cosine_similarity(query_emb, chunk_emb)
        similarities.append((chunk_text, score))
    
    similarities.sort(key=lambda x: x[1], reverse=True)
    top_k_chunks = [text for text, _ in similarities[:k]]

    return "\n\n".join(top_k_chunks)

# Optional: Use this to debug/top-k preview
def get_top_k_matches(query: str, k: int = 5):
    query_emb = model.encode(query)
    similarities = []

    for chunk_text, chunk_emb in document_chunks:
        score = cosine_similarity(query_emb, chunk_emb)
        similarities.append((chunk_text, score))
    
    similarities.sort(key=lambda x: x[1], reverse=True)

    print(f"\n🔍 Top {k} Results for Query: \"{query}\"\n")
    for i, (text, score) in enumerate(similarities[:k]):
        print(f"Result {i+1} [Score: {score:.4f}]\n{text}\n---")

# Optional direct run for testing
if __name__ == "__main__":
    query = input("Enter your query: ")
    get_top_k_matches(query)

def store_embeddings(uploaded_file, model_name="all-MiniLM-L6-v2", output_path="embeddings.pkl"):
    from sentence_transformers import SentenceTransformer
    import numpy as np
    import pickle

    model = SentenceTransformer(model_name)

    # Load and split the uploaded document
    text = uploaded_file.read().decode("utf-8")
    chunks = text.split(". ")  # Very simple chunking

    # Create (chunk, embedding) pairs
    chunk_embeddings = []
    for chunk in chunks:
        if chunk.strip():
            emb = model.encode(chunk.strip())
            chunk_embeddings.append((chunk.strip(), emb))

    # Save to file
    with open(output_path, "wb") as f:
        pickle.dump(chunk_embeddings, f)

    print("✅ Embeddings stored successfully.")

