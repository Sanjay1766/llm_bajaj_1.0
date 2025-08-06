import numpy as np
import pickle
from sentence_transformers import SentenceTransformer

# Load local model (no API needed)
model = SentenceTransformer('all-MiniLM-L6-v2')

# Your document chunks (replace/add your own later)
documents = [
    "The policy covers accidental damage for a period of 12 months.",
    "Employees are eligible for health insurance after 6 months of joining.",
    "The termination clause requires a 30-day notice period.",
    "Confidentiality must be maintained during and after employment.",
    "Performance reviews are conducted every 6 months."
]

# Generate embeddings
embedded_docs = []
for doc in documents:
    print(f"Embedding: {doc}")
    emb = model.encode(doc)
    embedded_docs.append((doc, emb))

# Save to embeddings.pkl
with open("embeddings.pkl", "wb") as f:
    pickle.dump(embedded_docs, f)

print("\n✅ Saved embeddings to 'embeddings.pkl'")
