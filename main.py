# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

app = FastAPI()

# Load index and data
index = faiss.read_index("wiki.index")
chunks = np.load("wiki_chunks.npy", allow_pickle=True)
model = SentenceTransformer("all-MiniLM-L6-v2")

class Query(BaseModel):
    question: str

@app.post("/search")
def search(q: Query):
    q_emb = model.encode([q.question]).astype("float32")
    D, I = index.search(q_emb, 5)

    results = [chunks[i] for i in I[0]]

    # Make it feel more "answer-like"
    combined = "\n\n".join(results)

    return {
        "question": q.question,
        "answer": combined,
        "matches": results
    }
