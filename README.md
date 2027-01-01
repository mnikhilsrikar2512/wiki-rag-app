# Wiki RAG App

Answers questions about AI from Wikipedia. It finds the most relevant passages with semantic search, then a local LLM writes an answer from them and lists its sources. No API keys are needed.

The index in this repo covers five articles: Artificial intelligence, Machine learning, Deep learning, Data science and Neural network.

## How it works

1. `ingest.py` downloads the articles, splits them into chunks of whole sentences, and stores their embeddings in a FAISS index.
2. `rag.py` finds the five closest passages to a question and drops any that are off topic.
3. The LLM, running in Ollama, answers from those passages. If none are close enough, the app says it could not find an answer.

`main.py` serves this as an API, and `Streamlit.py` as a web page.

## Setup

Install [Ollama](https://ollama.com) and start it, then:

```bash
git clone https://github.com/mnikhilsrikar2512/wiki-rag-app.git
cd wiki-rag-app
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
ollama pull mistral
```

To use another model, pull it and set `OLLAMA_MODEL`, for example `OLLAMA_MODEL=phi3:mini`.

## Run

```bash
streamlit run Streamlit.py    # web page
uvicorn main:app --reload     # API, with docs at http://127.0.0.1:8000/docs
```

## API

`POST /ask` returns a written answer with its sources:

```json
{"question": "What is machine learning?"}
```

```json
{
  "question": "What is machine learning?",
  "answer": "Machine learning is a field of study in artificial intelligence...",
  "sources": ["https://en.wikipedia.org/wiki/Machine_learning"]
}
```

`POST /search` takes the same request and returns the closest passages without using the LLM.

### Access keys

Set `API_KEYS` to give each customer their own key. Requests must then send it in the `X-API-Key` header, and removing a key ends that customer's access after a restart. Without `API_KEYS` the API is open, so only run it that way on your own computer.

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"   # makes a key
API_KEYS="acme:KEY1,beta:KEY2" uvicorn main:app
```

## Use other articles

Rebuild the index for any topic by naming articles, as titles or links:

```bash
python ingest.py "Solar power" "Wind power" https://en.wikipedia.org/wiki/Electric_battery
```

This replaces the current index. Without names, it uses `WIKI_URLS` in `ingest.py`.

## Tests

The tests need no Ollama, model download or internet:

```bash
pip install pytest httpx
python -m pytest
```

## License

The code is distributed under the **MIT License**. The Wikipedia text in `wiki_chunks.json` is available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and each passage lists its source article.

## Author

**Mangalampalli Nikhil Srikar** · [GitHub](https://github.com/mnikhilsrikar2512)
