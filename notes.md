# Refactoring Notes

## Main Design Decisions

I reorganized the original monolithic `main.py` into a modular, object-oriented structure.  
The primary separation of concerns was between:
- Embedding generation (`EmbeddingService`)
- Document persistence and retrieval (`DocumentStore`)
- RAG reasoning pipeline (`RagWorkflow`)
- HTTP routing (FastAPI routers)
- Dependency injection layer (`dependencies.py`)

This structure enables clearer responsibilities and makes each component independently testable.

## Trade-off Considered

I considered implementing an async version of the workflow and Qdrant client, but chose to keep the implementation synchronous to preserve functional behavior exactly as the original code.  
This avoids changing execution semantics, which was part of the instructions.

## Maintainability Improvements

- Removed global state and replaced it with explicit dependency injection.
- Encapsulated Qdrant logic inside a dedicated class with fallbacks.
- Isolated workflow logic from HTTP routes.
- Split system into modules for readability and extensibility.
- Ensured the RAG pipeline can be replaced or expanded (e.g., real embeddings, real LLM) without modifying the API layer.

The resulting structure is cleaner, easier to understand, more testable, and more maintainable for a production codebase.
