from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

import rag
from auth import customer

app = FastAPI(title="Wiki RAG App", dependencies=[Depends(customer)])


class Query(BaseModel):
    question: str = Field(max_length=2000)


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
