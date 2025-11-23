# import sys
# import os
# sys.path.append(os.path.dirname(__file__))
from fastapi import FastAPI
from pydantic import BaseModel
from doc_preprocess import DocumentPreprocessor
from vector_store import VectorStore
from search_engine import SearchEngine

app = FastAPI()

# ------- Load and Build Everything on Startup ------- #

DOCS_PATH = "data/docs"

print("📄 Loading documents...")
pre = DocumentPreprocessor(DOCS_PATH)
documents = pre.load_documents()

print("🔍 Initializing vector store and search engine...")
vector_store = VectorStore()               # ✅ Create vector store
engine = SearchEngine(vector_store, documents)

print("⚙️ Building vector index... this may take 5–10 seconds")
engine.index_documents(documents)          # or engine.build_index() depending on your class

print("✅ System ready!")


# ------- API Input Model ------- #

class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


# ------- API Endpoint ------- #

@app.post("/search")
def search_api(req: SearchRequest):
    results = engine.search(req.query, req.top_k)
    return {"results": results}

