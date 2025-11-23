import os
import hashlib
from bs4 import BeautifulSoup

class DocumentPreprocessor:
    def __init__(self, folder_path):
        self.folder_path = folder_path

    def clean_text(self, text):
        text = BeautifulSoup(text, "html.parser").get_text()
        text = text.lower()
        text = " ".join(text.split())
        return text

    def compute_hash(self, text):
        return hashlib.sha256(text.encode()).hexdigest()

    def load_documents(self):
        documents = []
        for file_name in os.listdir(self.folder_path):
            if file_name.endswith(".txt"):
                full_path = os.path.join(self.folder_path, file_name)

                with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                    raw_text = f.read()

                clean = self.clean_text(raw_text)
                doc_hash = self.compute_hash(clean)

                documents.append({
                    "doc_id": file_name.replace(".txt", ""),
                    "filename": file_name,
                    "text": clean,
                    "length": len(clean),
                    "hash": doc_hash
                })
        return documents
