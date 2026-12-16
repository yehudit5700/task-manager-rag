
import os
from dotenv import load_dotenv
from llama_index.embeddings.cohere import CohereEmbedding

from chunk_documents import create_chunks


load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")


def create_embeddings():
    if not COHERE_API_KEY:
        raise ValueError("COHERE_API_KEY was not found")

    # יצירת מודל Embeddings של Cohere
    embed_model = CohereEmbedding(
        api_key=COHERE_API_KEY,
        model_name="embed-multilingual-v3.0",
        input_type="search_document",
        max_tokens=512,
        embedding_types=["float"]
    )

    # קבלת כל 68 המקטעים
    chunks = create_chunks()

    # חילוץ הטקסט מכל מקטע
    texts = [chunk.text for chunk in chunks]

    # יצירת Embedding לכל המקטעים
    embeddings = embed_model.get_text_embedding_batch(texts)

    return chunks, embeddings


if __name__ == "__main__":
    chunks, embeddings = create_embeddings()

    print(f"Created embeddings for {len(embeddings)} chunks")
    print(f"Vector dimensions: {len(embeddings[0])}")
    print(f"First 5 values of first embedding: {embeddings[0][:5]}")
