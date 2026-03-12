# Wiki RAG App

A Retrieval-Augmented Generation (RAG) API built with FastAPI that retrieves knowledge from Wikipedia and generates context-aware AI responses.

This project demonstrates how modern AI systems combine semantic search, vector embeddings, and large language models to produce more accurate and grounded answers.

Instead of relying only on model training data, the system retrieves relevant information from Wikipedia and uses that context to generate the final response.

---

## Project Overview

Traditional language models answer questions based only on the data they were trained on. This can lead to hallucinations or outdated information.

Retrieval-Augmented Generation (RAG) solves this problem by retrieving relevant external knowledge before generating an answer.

This application implements a Wikipedia-powered RAG pipeline with the following workflow:

User Question
↓
FastAPI Endpoint
↓
Wikipedia Content Retrieval
↓
Text Chunking
↓
Vector Embeddings
↓
Similarity Search
↓
LLM Context Injection
↓
Generated Response

This approach improves response accuracy and allows AI systems to reference real knowledge sources.

---

## Features

* High-performance FastAPI API
* Wikipedia knowledge retrieval
* Semantic search using vector embeddings
* Context-aware answer generation
* Modular and extensible architecture
* Easy integration with web applications and APIs
* Scalable design for production systems

---

## Project Structure

```
wiki-rag-app
│
├── app
│   ├── main.py
│   │   FastAPI application entry point
│   │
│   ├── rag_pipeline.py
│   │   Retrieval and generation logic
│   │
│   ├── embeddings.py
│   │   Embedding model configuration
│   │
│   ├── vector_store.py
│   │   Vector database setup
│   │
│   └── wiki_loader.py
│       Wikipedia document retrieval
│
├── requirements.txt
│   Project dependencies
│
├── README.md
│   Project documentation
│
└── .gitignore
    Git ignored files
```

---

## Installation

### Step 1 — Clone the repository

```
git clone https://github.com/mnikhilsrikar2512/wiki-rag-app.git
cd wiki-rag-app
```

### Step 2 — Create a virtual environment

```
python -m venv venv
```

### Step 3 — Activate the environment

**Mac / Linux**

```
source venv/bin/activate
```

**Windows**

```
venv\Scripts\activate
```

### Step 4 — Install dependencies

```
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI server

```
uvicorn app.main:app --reload
```

The API will be available at

```
http://127.0.0.1:8000
```

Interactive API documentation

```
http://127.0.0.1:8000/docs
```

---

## API Usage

### Endpoint

```
POST /ask
```

### Request Example

```
{
  "question": "Who invented the telephone?"
}
```

### Response Example

```
{
  "answer": "Alexander Graham Bell is widely credited with inventing the telephone.",
  "sources": ["Wikipedia"]
}
```

---

## Technology Stack

* Python — Core programming language
* FastAPI — High performance API framework
* Wikipedia API — Knowledge source
* Vector embeddings — Semantic search
* Vector database — Efficient similarity search
* Large Language Models — Context-aware response generation

---

## Example Use Cases

* AI knowledge assistants
* Enterprise document search
* Internal company knowledge bases
* Research assistants
* Educational Q&A systems
* Customer support AI tools
* AI chatbots with grounded knowledge

---

## Future Improvements

* Redis caching for faster responses
* Hybrid search (vector + keyword)
* Streaming responses
* Authentication and rate limiting
* Multiple knowledge sources
* Docker containerization
* Frontend user interface
* Cloud deployment support

---

## Deployment Options

This application can be deployed using modern cloud infrastructure such as:

* Docker containers
* AWS EC2
* Azure App Service
* Google Cloud Run
* Kubernetes clusters

---

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push the branch
5. Create a Pull Request

---

## License

This project is distributed under the **MIT License**.

---

## Author

**Mangalampalli Nikhil Srikar**

GitHub
[https://github.com/mnikhilsrikar2512](https://github.com/mnikhilsrikar2512)
