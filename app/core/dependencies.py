from functools import lru_cache
from app.services.embeddings import EmbeddingService
from app.services.document_store import DocumentStore
from app.services.rag_workflow import RagWorkflow

@lru_cache()
def get_embedding_service():
    return EmbeddingService()

@lru_cache()
def get_document_store():
    return DocumentStore()

@lru_cache()
def get_rag():
    return RagWorkflow(
        embedder=get_embedding_service(),
        store=get_document_store()
    )
