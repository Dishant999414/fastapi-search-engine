import numpy as np
import faiss

class VectorStore:
    def __init__(self, dim=384):
        self.dim = dim
        self.index = faiss.IndexFlatIP(dim)
        self.doc_ids = []

    def add_embeddings(self, embeddings, ids):
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        embeddings = embeddings / norms

        self.index.add(embeddings)
        self.doc_ids.extend(ids)

    def search(self, query_embedding, top_k=5):
        query_embedding = query_embedding / np.linalg.norm(query_embedding)
        query_embedding = np.expand_dims(query_embedding, axis=0)

        scores, indices = self.index.search(query_embedding, top_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:
                continue
            results.append({
                "doc_id": self.doc_ids[idx],
                "score": float(score)
            })

        return results
