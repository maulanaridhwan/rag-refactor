from fastapi import APIRouter, Depends, HTTPException
import time
from app.models import QuestionRequest, DocumentRequest
from app.core.dependencies import get_rag, get_document_store, get_embedding_service

router = APIRouter()

@router.post("/ask")
def ask_question(req: QuestionRequest, rag = Depends(get_rag)):
    start = time.time()
    try:
        result = rag.ask(req.question)
        return {
            "question": req.question,
            "answer": result["answer"],
            "context_used": result.get("context", []),
            "latency_sec": round(time.time() - start, 3)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/add")
def add_document(
    req: DocumentRequest,
    embedder = Depends(get_embedding_service),
    store = Depends(get_document_store)
):
    try:
        emb = embedder.embed(req.text)
        doc_id = store.add_document(req.text, emb)
        return {"id": doc_id, "status": "added"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
def status(store = Depends(get_document_store)):
    return {
        "qdrant_ready": store.use_qdrant,
        "in_memory_docs_count": len(store.in_memory_docs),
        "graph_ready": True
    }
