```markdown
# Wiki RAG App

<p align="center">
  <strong>A Retrieval-Augmented Generation (RAG) API using FastAPI and Wikipedia</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue.svg">
  <img src="https://img.shields.io/badge/FastAPI-High%20Performance-green">
  <img src="https://img.shields.io/badge/Architecture-RAG-orange">
  <img src="https://img.shields.io/badge/Status-Active-success">
  <img src="https://img.shields.io/badge/License-MIT-lightgrey">
</p>

---

## Overview

**Wiki RAG App** is an AI-powered question answering API that uses **Retrieval-Augmented Generation (RAG)** to provide accurate answers based on information retrieved from Wikipedia.

Instead of relying purely on a language model’s internal knowledge, the system retrieves relevant information from Wikipedia, embeds it into vector space, and provides that context to the language model before generating an answer.

This approach significantly improves **accuracy, factual grounding, and explainability**.

---

## Key Features

- High-performance **FastAPI REST API**
- **Retrieval-Augmented Generation (RAG)** architecture
- **Wikipedia document retrieval**
- **Vector embeddings for semantic search**
- Context-aware answer generation
- Modular and extensible architecture
- Easily integrable with **web apps, mobile apps, or enterprise APIs**

---

## Architecture

```

User Query
│
▼
FastAPI Endpoint
│
▼
Wikipedia Content Retrieval
│
▼
Text Processing & Chunking
│
▼
Embedding Model
│
▼
Vector Database
│
▼
Similarity Search
│
▼
LLM Context Injection
│
▼
Generated Answer

```

---

## Project Structure

```

wiki-rag-app/
│
├── app/
│   ├── main.py
│   │   └── FastAPI application entry point
│   │
│   ├── rag_pipeline.py
│   │   └── Core RAG retrieval and generation pipeline
│   │
│   ├── embeddings.py
│   │   └── Embedding model configuration
│   │
│   ├── vector_store.py
│   │   └── Vector database initialization
│   │
│   └── wiki_loader.py
│       └── Wikipedia data retrieval module
│
├── requirements.txt
├── README.md
└── .gitignore

````

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/mnikhilsrikar2512/wiki-rag-app.git
cd wiki-rag-app
````

---

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

#### Mac / Linux

```bash
source venv/bin/activate
```

#### Windows

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

The application will be available at:

```
http://127.0.0.1:8000
```

Interactive API documentation (Swagger UI):

```
http://127.0.0.1:8000/docs
```

---

## API Reference

### Endpoint

```
POST /ask
```

---

### Request Body

```json
{
  "question": "Who invented the telephone?"
}
```

---

### Response

```json
{
  "answer": "Alexander Graham Bell is widely credited with inventing the telephone.",
  "sources": ["Wikipedia"]
}
```

---

## Technology Stack

| Technology            | Purpose                        |
| --------------------- | ------------------------------ |
| Python                | Core programming language      |
| FastAPI               | High-performance API framework |
| Wikipedia API         | Knowledge source               |
| Vector Embeddings     | Semantic similarity search     |
| Vector Database       | Efficient document retrieval   |
| Large Language Models | Answer generation              |

---

## Use Cases

The architecture can be extended for multiple real-world applications:

* AI knowledge assistants
* Enterprise document search
* Internal company knowledge bases
* AI research assistants
* Educational Q&A platforms
* Customer support automation
* Intelligent chatbots

---

## Performance Considerations

The system can be further optimized using:

* Redis caching
* Precomputed embeddings
* Hybrid search (keyword + vector)
* Batch document indexing
* Streaming responses

---

## Future Enhancements

Planned improvements include:

* Docker containerization
* Authentication and rate limiting
* Multi-source document retrieval
* Frontend user interface
* Production deployment configuration
* Observability and logging
* Scalable vector databases

---

## Deployment Options

The application can be deployed using:

* Docker
* AWS EC2
* Azure App Service
* Google Cloud Run
* Kubernetes clusters

---

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature/your-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push to your branch

```bash
git push origin feature/your-feature
```

5. Open a Pull Request

---

## License

This project is distributed under the **MIT License**.

---

## Author

**Mangalampalli Nikhil Srikar**

GitHub
[https://github.com/mnikhilsrikar2512](https://github.com/mnikhilsrikar2512)

---

## Acknowledgements

* FastAPI for high-performance API development
* Wikipedia for providing open knowledge
* Open-source AI communities advancing RAG architectures

---
