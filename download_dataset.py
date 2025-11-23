import os
from sklearn.datasets import fetch_20newsgroups

# Where to save .txt files
SAVE_DIR = "data/docs"
os.makedirs(SAVE_DIR, exist_ok=True)

MAX_DOCS = 180  # <-- Only 150 documents

print("📥 Downloading 20 Newsgroups dataset...")
dataset = fetch_20newsgroups(subset='train')

print("📝 Saving ONLY first 180 documents as TXT files...")

for i, text in enumerate(dataset.data[:MAX_DOCS]):  # LIMIT
    file_name = f"doc_{i:04d}.txt"
    path = os.path.join(SAVE_DIR, file_name)

    with open(path, "w", encoding="utf-8", errors="ignore") as f:
        f.write(text)

print("✅ Saved documents: 180")
print(f"📂 Location: {SAVE_DIR}")
