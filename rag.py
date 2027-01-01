import json
import os
from functools import lru_cache
from urllib.parse import unquote

import faiss
import requests
from sentence_transformers import SentenceTransformer

INDEX_PATH = "wiki.index"
CHUNKS_PATH = "wiki_chunks.json"
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")

# Passages further than this from the question (L2 distance) are treated as off topic
MAX_DISTANCE = 1.2
NOT_FOUND = "I could not find this in the indexed Wikipedia articles."

PROMPT = """Passages from Wikipedia:
{context}

Question: {question}

Answer the question clearly and concisely, using only the passages above.
Only if they say nothing that helps, reply with just this sentence: {not_found}"""


class LLMError(Exception):
    """The local Ollama model could not be used."""


@lru_cache
def get_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


@lru_cache
def load_index():
    with open(CHUNKS_PATH, encoding="utf-8") as f:
        return faiss.read_index(INDEX_PATH), json.load(f)


def topics():
    """The titles of the indexed articles."""
    urls = dict.fromkeys(c["source"] for c in load_index()[1])
    return [unquote(u.rsplit("/", 1)[-1]).replace("_", " ") for u in urls]


def search(question, k=5):
    """Returns the closest passages as {text, source, distance}, nearest first."""
    index, chunks = load_index()
    distances, ids = index.search(get_model().encode([question]).astype("float32"), k)
    return [
        {**chunks[i], "distance": float(d)}
        for d, i in zip(distances[0], ids[0]) if i != -1
    ]


def generate(prompt):
    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/chat",
            json={
                "model": OLLAMA_MODEL,
                "messages": [{"role": "user", "content": prompt}],
                "stream": False,
                "options": {"temperature": 0},
            },
            timeout=300,
        )
        response.raise_for_status()
    except requests.RequestException as e:
        raise LLMError(
            f"Could not get an answer from Ollama. Check that it is running "
            f"and that you ran: ollama pull {OLLAMA_MODEL}"
        ) from e
    return response.json()["message"]["content"].strip()


def answer(question):
    """Returns the answer, and the passages it was based on."""
    matches = [m for m in search(question) if m["distance"] <= MAX_DISTANCE]
    if not matches:
        return NOT_FOUND, []
    context = "\n\n".join(m["text"] for m in matches)
    prompt = PROMPT.format(not_found=NOT_FOUND, context=context, question=question)
    return generate(prompt), matches
