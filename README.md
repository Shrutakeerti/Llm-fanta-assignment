# RAG Technical Documentation Assistant

## Overview

This project is a Retrieval-Augmented Generation (RAG) based Technical Documentation Assistant built using:

* FastAPI
* LangGraph
* ChromaDB
* Sentence Transformers
* Groq LLM API

The system answers questions about technical documentation by retrieving relevant document chunks from a vector database and generating grounded responses using an LLM.

The workflow includes a self-corrective retrieval mechanism where retrieved documents are graded for relevance before answer generation.

---

# Features

* Technical document ingestion
* Automatic document chunking
* Embedding generation
* ChromaDB vector storage
* Semantic similarity search
* Query rewriting
* LLM-based document grading
* Conditional routing using LangGraph
* Retry mechanism for failed retrievals
* Source citations
* Feedback collection API
* FastAPI backend with Swagger documentation

---

# Architecture

```text
User Question
      │
      ▼
Query Analysis
      │
      ▼
Vector Retrieval
      │
      ▼
Document Grading
      │
      ├───────────────► Retry Retrieval
      │                      ▲
      │                      │
      └──── No Relevant Docs─┘

      ▼
Answer Generation
      │
      ▼
Final Response + Citations
```

---

# Project Structure

```text
rag-tech-doc-assistant/
│
├── app/
│   ├── config.py
│   ├── main.py
│
├── api/
│   └── routes.py
│
├── graph/
│   ├── state.py
│   ├── workflow.py
│   └── nodes.py
│
├── rag/
│   ├── ingest.py
│   ├── retriever.py
│   ├── embeddings.py
│   └── vectorstore.py
│
├── llm/
│   └── groq_client.py
│
├── models/
│   └── schemas.py
│
├── docs/
│   ├── fastapi.md
│   ├── langgraph.md
│   ├── pydantic.md
│
├── storage/
│   └── feedback.json
│
├── ingest_run.py
├── run.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

# LangGraph Workflow

## Node 1: Query Analysis

Purpose:

* Rewrite user queries
* Improve semantic retrieval quality

Input:

```python
question
```

Output:

```python
rewritten_query
```

---

## Node 2: Retrieval

Purpose:

* Search ChromaDB
* Return top relevant document chunks

Input:

```python
rewritten_query
```

Output:

```python
retrieved_docs
```

---

## Node 3: Document Grading

Purpose:

* Verify chunk relevance
* Filter irrelevant chunks
* Support self-corrective retrieval

Output:

```python
relevant_docs
```

---

## Node 4: Generation

Purpose:

* Generate final grounded response
* Include document citations

Output:

```python
answer
```

---

# Document Ingestion Pipeline

The ingestion process:

1. Load Markdown documents
2. Split documents into chunks
3. Generate embeddings
4. Store embeddings in ChromaDB

Chunking configuration:

```python
chunk_size = 800
chunk_overlap = 100
```

Reason:

* Preserves technical context
* Avoids fragmented documentation
* Improves retrieval quality

---

# Embedding Model

Model:

```text
BAAI/bge-small-en-v1.5
```

Reason:

* Lightweight
* High-quality semantic embeddings
* Fast local inference

---

# LLM Configuration

Provider:

```text
Groq
```

Model:

```text
llama-3.3-70b-versatile
```

Reason:

* Fast inference
* Free tier availability
* Strong reasoning capability

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
cd rag-tech-doc-assistant
```

---

## Create Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a file named:

```text
.env
```

Add:

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

# Index Documents

Run:

```bash
python ingest_run.py
```

Expected output:

```text
Processing fastapi.md
Processing langgraph.md
Processing pydantic.md

Successfully indexed X chunks.
```

---

# Start Application

Run:

```bash
python run.py
```

Expected output:

```text
Uvicorn running on http://0.0.0.0:8000
```

---

# API Documentation

Swagger UI:

```text
http://localhost:8000/docs
```

---

# API Endpoints

## POST /query

Submit a question.

Request:

```json
{
  "question": "What is FastAPI?"
}
```

Response:

```json
{
  "answer": "FastAPI is a modern Python framework..."
}
```

---

## POST /ingest

Upload a new document.

---

## GET /documents

List indexed documents.

Response:

```json
{
  "documents": [
    "fastapi.md",
    "langgraph.md",
    "pydantic.md"
  ]
}
```

---

## POST /feedback

Store user feedback.

Request:

```json
{
  "question": "What is FastAPI?",
  "answer": "Generated answer",
  "rating": "up",
  "comment": "Helpful response"
}
```

---

# Design Decisions

## Why ChromaDB?

* Easy local setup
* Lightweight
* Good integration with LangChain ecosystem

## Why LangGraph?

* Explicit workflow orchestration
* Conditional routing
* Self-corrective RAG support

## Why Groq?

* Fast response times
* Free developer access
* High-quality Llama models

## Why Document Grading?

Traditional RAG may retrieve irrelevant chunks.

Document grading improves answer quality by:

* Filtering irrelevant context
* Supporting retry logic
* Reducing hallucinations

---

# Future Improvements

If additional time were available:

* Hallucination detection node
* Web search fallback
* Streamlit frontend
* Conversation memory
* Hybrid retrieval (BM25 + embeddings)
* Multi-document citation support
* Reranking models

---

# Assumptions

* Documentation corpus is relatively small
* Documents are stored locally
* Groq API availability is assumed
* Single-user local deployment

---

# Author

Shrutakeerti Datta

AI/ML Engineer Intern Assignment

Express Analytics
