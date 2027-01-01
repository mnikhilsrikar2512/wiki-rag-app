import json
import re
import sys

from urllib.parse import quote

import faiss
import requests
from bs4 import BeautifulSoup

from rag import CHUNKS_PATH, INDEX_PATH, get_model

WIKI_URLS = [
    "https://en.wikipedia.org/wiki/Artificial_intelligence",
    "https://en.wikipedia.org/wiki/Machine_learning",
    "https://en.wikipedia.org/wiki/Deep_learning",
    "https://en.wikipedia.org/wiki/Data_science",
    "https://en.wikipedia.org/wiki/Neural_network",
]


def article_url(name):
    """Accepts a link, or a title such as "Solar power"."""
    if name.startswith("https://"):
        return name
    return "https://en.wikipedia.org/wiki/" + quote(name.strip().replace(" ", "_"))


def fetch_wiki(url):
    response = requests.get(url, headers={"User-Agent": "wiki-rag-app/1.0"}, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    content = soup.select_one("#mw-content-text") or soup.select_one("main")
    if not content:
        return ""
    for tag in content.select("sup.reference, style, .mwe-math-element"):
        tag.decompose()
    paragraphs = [" ".join(p.get_text().split()) for p in content.find_all("p")]
    return "\n".join(p for p in paragraphs if p)


def chunk(text, size=800):
    """Groups whole sentences into chunks of about `size` characters."""
    chunks, current = [], ""
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        if current and len(current) + len(sentence) + 1 > size:
            chunks.append(current)
            current = ""
        current = f"{current} {sentence}".strip()
    if current:
        chunks.append(current)
    return chunks


def main(articles=WIKI_URLS):
    chunks = []
    for url in map(article_url, articles):
        parts = chunk(fetch_wiki(url))
        chunks.extend({"text": part, "source": url} for part in parts)
        print(f"{url}: {len(parts)} chunks")

    if not chunks:
        raise RuntimeError("No content was ingested.")

    embeddings = get_model().encode([c["text"] for c in chunks]).astype("float32")
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    faiss.write_index(index, INDEX_PATH)
    with open(CHUNKS_PATH, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=0)
    print(f"Saved {len(chunks)} chunks to {INDEX_PATH} and {CHUNKS_PATH}")


if __name__ == "__main__":
    main(sys.argv[1:] or WIKI_URLS)
