
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "structured_data.json"


def load_structured_data():
    """Load structured information from the JSON file."""
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def search_structured_data(query="", item_type=None):
    """Search structured information by type and keywords."""

    data = load_structured_data()
    results = []

    keywords = query.lower().split()

    for item in data:

        # סינון לפי סוג המידע
        if item_type and item["type"] != item_type:
            continue

        description = item["description"].lower()
        source_file = item["source_file"].lower()

        # אם אין מילות חיפוש, מחזירים את כל הפריטים מהסוג המבוקש
        if not keywords:
            results.append(item)
            continue

        # חיפוש לפי מילות מפתח
        if any(
            keyword in description or keyword in source_file
            for keyword in keywords
        ):
            results.append(item)

    return results


if __name__ == "__main__":

    print("Searching for warnings...\n")

    results = search_structured_data(item_type="warning")

    print(f"Found {len(results)} warnings:\n")

    for result in results[:5]:
        print(f"Type: {result['type']}")
        print(f"Description: {result['description']}")
        print(f"Source: {result['source_file']}")
        print(f"Location: {result['location']}")
        print("-" * 50)
