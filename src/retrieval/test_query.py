import chromadb
from chromadb.utils import embedding_functions

# Same embedding model you used during ingestion
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(path="data/chroma")

collection = client.get_collection(
    name="stoic_texts",
    embedding_function=embedding_function
)

results = collection.query(
    query_texts=["What is virtue according to Marcus Aurelius?"],
    n_results=3,
    where={"author": "Marcus Aurelius"}
)

for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
    print(meta)
    print(doc[:200])
    print("-" * 50)