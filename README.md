# 🧩 RAG Service Refactor — Code Quality Test

This repository contains a **refactored version** of the original single-file RAG (Retrieval-Augmented Generation) application.
The goal of this exercise is to demonstrate code structuring, separation of concerns, and maintainability using good software engineering practices.

The application provides a simple RAG workflow using:

* **FastAPI**
* **LangGraph**
* **Qdrant Vector Store** (with in-memory fallback)
* **Dummy Embeddings**
* **Minimal Retrieval + Answering Flow**

The external API behavior remains the same as the original implementation, but the internal structure has been reorganized following OOP principles.

---

# ✅ Features

### 🔍 Document Storage

* Store documents using Qdrant
* Automatic fallback to in-memory storage when Qdrant is unavailable

### 💬 RAG Workflow

* Accepts a question (`/ask`)
* Generates an embedding
* Retrieves the top-K similar documents
* Returns:

  * the answer
  * the context used
  * the processing latency

### ➕ Content Ingestion

* Add documents through `/add`
* All documents are embedded and stored for retrieval

### 🛠 Status & Health

* `/status` confirms whether Qdrant is active or fallback is used

---

# 🚀 Running the Project

## 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

# 2️⃣ Start Qdrant

### Local Qdrant via Docker

```bash
docker run -p 6333:6333 qdrant/qdrant
```

Verify:

[http://localhost:6333](http://localhost:6333)

You should see:

```json
{"title": "Qdrant"}
```

---

# 3️⃣ Start FastAPI

```bash
uvicorn app.main:app --reload
```

API docs available at:

 [http://localhost:8000/docs](http://localhost:8000/docs)

---

# 🧪 API Endpoints

## ➕ Add Document

```
POST /add
{
    "text": "Python is a programming language"
}
```

## ❓ Ask a Question

```
POST /ask
{
    "question": "what is python?"
}
```

Example response:

```json
{
    "question": "what is python?",
    "answer": "I found this: 'Python is a programming language'",
    "context_used": ["Python is a programming language"],
    "latency_sec": 0.001
}
```

## 📊 Status

```
GET /status
```

Response example:

```json
{
    "mode": "qdrant",
    "collections": ["documents"]
}
```

---

# 🧠 Design Notes

Full explanation in `notes.md`, including:

* Main Design Decisions
* Trade-offs Considered
* Maintainability Improvements

---

# 🎯 Summary

This refactored implementation:

* Eliminates global state
* Separates concerns across clean modules
* Makes dependency injection explicit
* Improves readability and maintenance
* Maintains original API behavior
* Ensures production-friendly structure
* Provides easy extensibility (swap embedding model, store backend, etc.)

---