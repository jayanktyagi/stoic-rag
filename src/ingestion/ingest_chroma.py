import json
from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions


CHROMA_DIR =  Path("data/chroma")
CHUNKS_DIR = Path("data/chunks")

# Ensure directories exist
CHROMA_DIR.mkdir(parents=True, exist_ok=True)

embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction("all-MiniLM-L6-v2")

def ingest_file(collection, json1_path: Path):
    documents = []
    metadatas = []
    ids = []

    with json1_path.open("r", encoding="utf-8") as f:
       for i,line in enumerate(f):
           record = json.loads(line)

           documents.append(record["text"])
           metadatas.append(record["metadata"])
           ids.append(f"{json1_path.stem}_{i}")

    collection.add(documents=documents, metadatas=metadatas, ids=ids)
    print(f" ingested {len(documents)} documents from {json1_path.name}")

def main():
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    collection = client.get_or_create_collection(name="stoic_texts", embedding_function=embedding_function)

    for json1_file in CHUNKS_DIR.glob("*.jsonl"):
        ingest_file(collection, json1_file)

    print("Chroma ingestion complete")

if __name__ == "__main__":
    main()