from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

import rag

app = FastAPI(title="Wiki RAG App")


class Query(BaseModel):
    question: str


@app.post("/ask")
def ask(q: Query):
    """Answers the question with the local LLM, using the closest Wikipedia passages."""
    try:
        answer, matches = rag.answer(q.question)
    except rag.LLMError as e:
        raise HTTPException(status_code=503, detail=str(e))
    return {
        "question": q.question,
        "answer": answer,
        "sources": list(dict.fromkeys(m["source"] for m in matches)),
    }


@app.post("/search")
def search(q: Query):
    """Returns the closest Wikipedia passages without using the LLM."""
    return {"question": q.question, "matches": rag.search(q.question)}
