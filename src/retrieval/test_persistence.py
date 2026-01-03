import chromadb
from chromadb.utils import embedding_functions

client = chromadb.Client(
    chromadb.config.Settings(
        persist_directory="data/chroma"
    )
)

collection = client.get_collection(
    name="stoic_texts",
    embedding_function=embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )
)

print("Number of chunks in Chroma:", collection.count())