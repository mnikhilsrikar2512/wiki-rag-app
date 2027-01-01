# Wiki RAG App

Answers questions from the Wikipedia articles you choose, and lists its sources. It runs fully on your computer with a local AI model, so it needs no paid AI service.

![A question about deep learning with its answer](screenshot.png)

## Features

- **Any topic:** build the index from article titles or links
- **Answers with sources:** written only from the passages it found
- **Says when it doesn't know:** off-topic questions never reach the AI
- **Web page and API:** with optional access keys

The index in this repo covers five articles: Artificial intelligence, Machine learning, Deep learning, Data science and Neural network.

## How it works

1. `ingest.py` downloads the articles, splits them into chunks of whole sentences, and stores their embeddings in a FAISS index.
2. `rag.py` finds the five closest passages to a question and drops any that are off topic.
3. The LLM, running in Ollama, answers from those passages. If none are close enough, the app says it could not find an answer.

`main.py` serves this as an API, and `Streamlit.py` as a web page.

## Setup

Install Python 3.10 or newer and [Ollama](https://ollama.com), start Ollama, then:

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
uvicorn main:app              # API, with docs at http://127.0.0.1:8000/docs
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

`POST /search` takes the same request and returns the closest passages without using the LLM. Questions can be up to 2,000 characters.

### Access keys

Set `API_KEYS` to give each customer their own key. Requests must then send it in the `X-API-Key` header, and removing a key ends that customer's access after a restart. Without `API_KEYS` the API is open, so only run it that way on your own computer.

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"   # makes a key
API_KEYS="acme:KEY1,beta:KEY2" uvicorn main:app
```

## Choose the articles

Rebuild the index for any topic by naming articles, as titles or links:

```bash
python ingest.py "Solar power" "Wind power" https://en.wikipedia.org/wiki/Electric_battery
```

This replaces the current index, so restart the app afterwards. Without names, it uses `WIKI_URLS` in `ingest.py`.

## Tests

The tests need no Ollama, model download or internet:

```bash
pip install pytest httpx
python -m pytest
```

## Wikipedia text

The Wikipedia text in `wiki_chunks.json` is available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and each passage lists its source article.

## Author

**Mangalampalli Nikhil Srikar** · [GitHub](https://github.com/mnikhilsrikar2512)
