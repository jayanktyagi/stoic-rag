import chromadb
from chromadb.utils import embedding_functions
from chromadb.config import Settings

CHROMA_DIR = "data/chroma"
COLLECTION_NAME = "stoic_texts"

embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(
    path=CHROMA_DIR,
    settings=Settings(
        anonymized_telemetry=False
    )
)

collection = client.get_or_create_collection(name=COLLECTION_NAME,embedding_function=embedding_fn)

def retrieve_chunks(query: str, filters = None,top_k: int = 5):
    results = collection.query(
        query_texts=query,
        n_results=top_k,
        where=filters
    )
    
    chunks = []

    for i in range(len(results["documents"][0])):
        chunks.append({
            "text":results["documents"][0][i],
            "metadata": results["metadatas"][0][i]
            })

    return chunks