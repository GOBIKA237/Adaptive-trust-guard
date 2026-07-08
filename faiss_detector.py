from pathlib import Path

import faiss
import joblib
import numpy as np
from sentence_transformers import SentenceTransformer

# ----------------------------
# Paths
# ----------------------------

VECTOR_DIR = Path("vectorstore")

INDEX_FILE = VECTOR_DIR / "malicious.index"
META_FILE = VECTOR_DIR / "metadata.pkl"

# ----------------------------
# Load model
# ----------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")

# ----------------------------
# Load saved FAISS index
# ----------------------------

index = faiss.read_index(str(INDEX_FILE))

KNOWN_ATTACKS = joblib.load(META_FILE)


# ----------------------------
# Search
# ----------------------------

def faiss_check(prompt: str, top_k: int = 5):

    embedding = model.encode(
        [prompt],
        convert_to_numpy=True
    ).astype(np.float32)

    faiss.normalize_L2(embedding)

    scores, indices = index.search(
        embedding,
        top_k
    )

    matches = []

    for score, idx in zip(scores[0], indices[0]):

        matches.append({
            "attack": KNOWN_ATTACKS[idx],
            "similarity": round(float(score), 3)
        })

    return {
        "detected": matches[0]["similarity"] >= 0.70,
        "best_match": matches[0],
        "top_matches": matches
    }