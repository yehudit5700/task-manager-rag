from llama_index.core.node_parser import SentenceSplitter

from load_documents import load_documents


def create_chunks():
    # טעינת המסמכים
    documents = load_documents()

    # יצירת מחלק שמחלק את המסמכים למקטעים
    splitter = SentenceSplitter(
        chunk_size=512,
        chunk_overlap=50
    )

    # חלוקת המסמכים למקטעים
    nodes = splitter.get_nodes_from_documents(documents)

    return nodes


if __name__ == "__main__":
    chunks = create_chunks()

    print(f"Created {len(chunks)} chunks")

    for i, chunk in enumerate(chunks[:5], start=1):
        print(f"\n--- Chunk {i} ---")
        print(chunk.text[:300])