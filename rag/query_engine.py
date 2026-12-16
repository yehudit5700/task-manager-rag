
import os

os.environ["SSL_CERT_FILE"] = r"C:\ProgramData\NetFree\CA\netfree-ca-bundle-curl.crt"
os.environ["REQUESTS_CA_BUNDLE"] = r"C:\ProgramData\NetFree\CA\netfree-ca-bundle-curl.crt"
from dotenv import load_dotenv
from pinecone import Pinecone

from llama_index.core import VectorStoreIndex
from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.response_synthesizers import get_response_synthesizer

from llama_index.embeddings.cohere import CohereEmbedding
from llama_index.llms.cohere import Cohere
from llama_index.vector_stores.pinecone import PineconeVectorStore

load_dotenv(override=True)

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

INDEX_NAME = "task-manager-rag-v2"


def create_query_engine():
    if not COHERE_API_KEY or not PINECONE_API_KEY:
        raise ValueError("Missing API key")

    pc = Pinecone(api_key=PINECONE_API_KEY)
    pinecone_index = pc.Index(INDEX_NAME)

    vector_store = PineconeVectorStore(
        pinecone_index=pinecone_index
    )

    embed_model = CohereEmbedding(
        api_key=COHERE_API_KEY,
        model_name="embed-multilingual-v3.0",
        input_type="search_query",
        max_tokens=512,
        embedding_types=["float"]
    )

    llm = Cohere(
        api_key=COHERE_API_KEY,
        model="command-a-03-2025"
    )

    index = VectorStoreIndex.from_vector_store(
        vector_store=vector_store,
        embed_model=embed_model
    )

    retriever = index.as_retriever(similarity_top_k=3)

    response_synthesizer = get_response_synthesizer(
        response_mode="compact",
        llm=llm
    )

    query_engine = RetrieverQueryEngine(
        retriever=retriever,
        response_synthesizer=response_synthesizer
    )

    return query_engine


if __name__ == "__main__":
    engine = create_query_engine()

    question = "What are the main limitations of the Task Manager project?"

    response = engine.query(question)

    print("\nAI Answer:\n")
    print(response)
