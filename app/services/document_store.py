from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance

class DocumentStore:
    def __init__(self, collection_name="demo_collection", vector_size=128):
        self.use_qdrant = False
        self.collection_name = collection_name
        self.vector_size = vector_size
        self.in_memory_docs = []

        try:
            self.client = QdrantClient("http://localhost:6333")
            self.client.recreate_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=self.vector_size, distance=Distance.COSINE),
            )
            self.use_qdrant = True
        except Exception:
            print("⚠️  Qdrant unavailable. Using in-memory fallback.")

    def add_document(self, text, embedding):
        doc_id = len(self.in_memory_docs)

        payload = {"text": text}

        if self.use_qdrant:
            self.client.upsert(
                collection_name=self.collection_name,
                points=[PointStruct(id=doc_id, vector=embedding, payload=payload)]
            )
        else:
            self.in_memory_docs.append(text)

        return doc_id

    def search(self, embedding, limit=2):
        if self.use_qdrant:
            hits = self.client.search(
                collection_name=self.collection_name,
                query_vector=embedding,
                limit=limit
            )
            return [h.payload["text"] for h in hits]

        # Fallback to in-memory search
        query_str = ""
        results = []

        for doc in self.in_memory_docs:
            if query_str.lower() in doc.lower():
                results.append(doc)

        if not results and self.in_memory_docs:
            return [self.in_memory_docs[0]]

        return results
