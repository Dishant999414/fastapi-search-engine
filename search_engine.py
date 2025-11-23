from embedder import Embedder
from vector_store import VectorStore

class SearchEngine:
    def __init__(self, vector_store, documents):
        self.embedder = Embedder()
        self.vector_store = vector_store
        self.documents = documents

        # Index documents immediately
        self.index_documents(documents)

    def index_documents(self, documents):
        embeddings = []
        ids = []

        for i, doc in enumerate(documents):
            emb = self.embedder.embed_text(doc["text"])
            embeddings.append(emb)

            # using doc_id instead of id
            ids.append(doc["doc_id"])

        self.vector_store.add_embeddings(embeddings, ids)

    def search(self, query, top_k=5):
        query_embedding = self.embedder.embed_text(query)
        results = self.vector_store.search(query_embedding, top_k)
        return results
