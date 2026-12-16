
import os
from dotenv import load_dotenv
from pinecone import Pinecone
from llama_index.vector_stores.pinecone import PineconeVectorStore

from create_embeddings import create_embeddings

load_dotenv(override=True)

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = "task-manager-rag-v2"


def store_vectors():
    if not PINECONE_API_KEY:
        raise ValueError("PINECONE_API_KEY was not found")

    pc = Pinecone(api_key=PINECONE_API_KEY)
    pinecone_index = pc.Index(INDEX_NAME)

    vector_store = PineconeVectorStore(
        pinecone_index=pinecone_index
    )

    chunks, embeddings = create_embeddings()

    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        chunk.embedding = embedding
        chunk.id_ = f"task-manager-chunk-{i}"

    vector_ids = vector_store.add(chunks)

    stats = pinecone_index.describe_index_stats()

    print("Vectors stored successfully!")
    print(f"Uploaded: {len(vector_ids)}")
    print(f"Total vectors in Pinecone: {stats.total_vector_count}")


if __name__ == "__main__":
    store_vectors()
