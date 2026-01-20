# ingest_wiki.py
import requests
from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os

WIKI_URLS = [
    "https://en.wikipedia.org/wiki/Artificial_intelligence",
    "https://en.wikipedia.org/wiki/Machine_learning",
    "https://en.wikipedia.org/wiki/Deep_learning",
    "https://en.wikipedia.org/wiki/Data_science",
    "https://en.wikipedia.org/wiki/Neural_network",
]

def fetch_wiki(url):
    html = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}).text
    soup = BeautifulSoup(html, "html.parser")
    content = soup.select_one("#mw-content-text") or soup.select_one("main")
    if not content:
        return ""
    paragraphs = [p.get_text() for p in content.find_all("p") if p.get_text(strip=True)]
    return "\n".join(paragraphs)

def chunk(text, size=500):
    return [text[i:i+size] for i in range(0, len(text), size)]

print("Working directory:", os.getcwd())

all_chunks = []

for url in WIKI_URLS:
    print(f"Fetching: {url}")
    text = fetch_wiki(url)
    if not text.strip():
        print("  Skipped (no content)")
        continue
    parts = chunk(text)
    all_chunks.extend(parts)
    print(f"  Chunks added: {len(parts)}")

if not all_chunks:
    raise RuntimeError("No content was ingested.")

print("Total chunks:", len(all_chunks))

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(all_chunks, convert_to_numpy=True).astype("float32")

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

faiss.write_index(index, "wiki.index")
np.save("wiki_chunks.npy", np.array(all_chunks, dtype=object))

print("Files written: wiki.index, wiki_chunks.npy")
