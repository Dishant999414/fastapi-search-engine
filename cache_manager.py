import os
import json
from datetime import datetime

class CacheManager:
    def __init__(self, cache_path="cache/embeddings.json"):
        self.cache_path = cache_path

        # FIX: absolute path resolve
        folder = os.path.dirname(os.path.abspath(cache_path))
        os.makedirs(folder, exist_ok=True)

        # load cache file
        if os.path.exists(self.cache_path):
            with open(self.cache_path, "r") as f:
                try:
                    self.cache = json.load(f)
                except:
                    self.cache = {}
        else:
            self.cache = {}

    def get(self, doc_id):
        return self.cache.get(doc_id, None)

    def update(self, doc_id, embedding, hash_value):
        self.cache[doc_id] = {
            "embedding": embedding,
            "hash": hash_value,
            "updated_at": str(datetime.now())
        }
        self._save()

    def _save(self):
        with open(self.cache_path, "w") as f:
            json.dump(self.cache, f)
