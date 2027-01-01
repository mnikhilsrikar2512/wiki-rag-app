"""Runs without Ollama, the embedding model or the internet."""
import faiss
import numpy as np
import pytest
import requests
from fastapi.testclient import TestClient

import auth
import rag
from ingest import article_url, chunk
from main import app

client = TestClient(app)


class FakeModel:
    """Places questions about AI next to the first passage, and others far from both."""
    def encode(self, texts):
        return np.array([[0, 0] if "AI" in t else [9, 9] for t in texts])


@pytest.fixture(autouse=True)
def small_index(monkeypatch):
    index = faiss.IndexFlatL2(2)
    index.add(np.array([[0, 0], [0, 2]], dtype="float32"))
    chunks = [{"text": "AI is a field of research.", "source": "wiki/AI"},
              {"text": "Unrelated passage.", "source": "wiki/Other"}]
    monkeypatch.setattr(rag, "get_model", FakeModel)
    monkeypatch.setattr(rag, "load_index", lambda: (index, chunks))


def test_ask_answers_from_close_passages_only(monkeypatch):
    prompts = []
    monkeypatch.setattr(rag, "generate", lambda p: prompts.append(p) or "A field of research.")

    response = client.post("/ask", json={"question": "What is AI?"})

    assert response.json() == {
        "question": "What is AI?", "answer": "A field of research.", "sources": ["wiki/AI"],
    }
    assert "AI is a field of research." in prompts[0]
    assert "Unrelated passage." not in prompts[0]


def test_off_topic_question_does_not_reach_the_llm(monkeypatch):
    monkeypatch.setattr(rag, "generate", lambda p: pytest.fail("LLM was called"))
    body = client.post("/ask", json={"question": "Best pizza?"}).json()
    assert body["answer"] == rag.NOT_FOUND
    assert body["sources"] == []


def test_ask_explains_when_ollama_is_not_running(monkeypatch):
    def refuse(*args, **kwargs):
        raise requests.ConnectionError
    monkeypatch.setattr(rag.requests, "post", refuse)
    response = client.post("/ask", json={"question": "What is AI?"})
    assert response.status_code == 503
    assert "ollama pull" in response.json()["detail"]


def test_search_returns_passages_with_sources():
    matches = client.post("/search", json={"question": "What is AI?"}).json()["matches"]
    assert matches[0] == {"text": "AI is a field of research.", "source": "wiki/AI", "distance": 0.0}


def test_chunks_keep_sentences_whole():
    sentences = [f"Sentence number {i} is here." for i in range(20)]
    chunks = chunk(" ".join(sentences), size=100)
    assert " ".join(chunks) == " ".join(sentences)
    assert all(c.endswith(".") and len(c) <= 100 for c in chunks)


def test_requests_need_a_key_once_keys_are_set(monkeypatch):
    monkeypatch.setattr(auth, "API_KEYS", {"acme": "secret-key"})
    body = {"question": "hi"}
    assert client.post("/search", json=body).status_code == 401
    assert client.post("/search", json=body, headers={"X-API-Key": "wrong"}).status_code == 401
    assert client.post("/search", json=body, headers={"X-API-Key": "secret-key"}).status_code == 200


def test_very_long_input_is_refused():
    assert client.post("/search", json={"question": "x" * 2001}).status_code == 422


def test_articles_by_title_or_link(monkeypatch):
    assert article_url("Solar power") == "https://en.wikipedia.org/wiki/Solar_power"
    assert article_url("Café?") == "https://en.wikipedia.org/wiki/Caf%C3%A9%3F"
    assert article_url("https://hi.wikipedia.org/wiki/X") == "https://hi.wikipedia.org/wiki/X"
    chunks = [{"text": "", "source": article_url(t)} for t in ("Solar power", "Solar power", "Café?")]
    monkeypatch.setattr(rag, "load_index", lambda: (None, chunks))
    assert rag.topics() == ["Solar power", "Café?"]
