
from pathlib import Path
from llama_index.core import SimpleDirectoryReader

# נתיב לתיקיית הפרויקט הראשית
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# תיקיות התיעוד
CLAUDE_DOCS = PROJECT_ROOT / "docs" / "claude"
KIRO_DOCS = PROJECT_ROOT / "docs" / "kiro"


def load_documents():
    """Load Markdown documentation from Claude and Kiro."""

    documents = []

    # טעינת המסמכים של Claude
    claude_reader = SimpleDirectoryReader(
        input_dir=str(CLAUDE_DOCS),
        recursive=True,
        required_exts=[".md"]
    )
    claude_documents = claude_reader.load_data()

    # הוספת מידע על מקור המסמכים
    for document in claude_documents:
        document.metadata["source_tool"] = "Claude"
        documents.append(document)

    # טעינת המסמכים של Kiro
    kiro_reader = SimpleDirectoryReader(
        input_dir=str(KIRO_DOCS),
        recursive=True,
        required_exts=[".md"]
    )
    kiro_documents = kiro_reader.load_data()

    # הוספת מידע על מקור המסמכים
    for document in kiro_documents:
        document.metadata["source_tool"] = "Kiro"
        documents.append(document)

    return documents


if __name__ == "__main__":
    docs = load_documents()

    print(f"Loaded {len(docs)} documents")

    for doc in docs:
        print(
            f"- {doc.metadata.get('source_tool')}: "
            f"{doc.metadata.get('file_name', 'Unknown file')}"
        )
