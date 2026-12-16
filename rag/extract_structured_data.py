
import os

# הגדרות אבטחה עבור NetFree
os.environ["SSL_CERT_FILE"] = (
    r"C:\ProgramData\NetFree\CA\netfree-ca-bundle-curl.crt"
)
os.environ["REQUESTS_CA_BUNDLE"] = (
    r"C:\ProgramData\NetFree\CA\netfree-ca-bundle-curl.crt"
)

import json
from pathlib import Path

import cohere
from dotenv import load_dotenv


# נתיבי הפרויקט
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DOCS_DIRS = [
    PROJECT_ROOT / "docs" / "claude",
    PROJECT_ROOT / "docs" / "kiro"
]

OUTPUT_FILE = Path(__file__).resolve().parent / "structured_data.json"

# טעינת מפתח Cohere
load_dotenv(override=True)

COHERE_API_KEY = os.getenv("COHERE_API_KEY")

if not COHERE_API_KEY:
    raise ValueError("COHERE_API_KEY was not found in .env")

client = cohere.ClientV2(api_key=COHERE_API_KEY)


def extract_from_document(file_path):
    """Extract structured information from one Markdown document."""

    content = file_path.read_text(encoding="utf-8")

    prompt = f"""
You are extracting structured information from software documentation.

Find important information belonging to these types:

1. decision: technical decisions and design choices.
2. warning: bugs, limitations, risks and problems.
3. dependency: libraries, frameworks and external services.

Return a JSON object with this exact structure:

{{
    "items": [
        {{
            "type": "decision",
            "description": "Description of the information",
            "source_file": "{file_path.name}",
            "location": "Relevant Markdown heading"
        }}
    ]
}}

Rules:
- The type must be decision, warning or dependency.
- Use only information explicitly stated in the document.
- Do not invent facts.
- Use the relevant Markdown heading as location.
- If no relevant information exists, return {{"items": []}}.
- Return valid JSON only, without Markdown code fences.

DOCUMENT:
{content}
"""

    response = client.chat(
        model="command-a-03-2025",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={"type": "json_object"}
    )

    result = response.message.content[0].text.strip()

    data = json.loads(result)

    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        raise ValueError("Cohere returned an unexpected JSON structure")

    valid_types = {"decision", "warning", "dependency"}
    items = []

    for item in data["items"]:
        if not isinstance(item, dict):
            continue

        if item.get("type") not in valid_types:
            continue

        if not item.get("description"):
            continue

        items.append({
            "type": item["type"],
            "description": item["description"],
            "source_file": file_path.name,
            "location": item.get("location", "Not specified")
        })

    return items


def extract_structured_data():
    """Extract information from all documentation files."""

    all_items = []

    for docs_dir in DOCS_DIRS:
        for file_path in sorted(docs_dir.glob("*.md")):

            print(f"\nProcessing: {file_path.name}")

            try:
                items = extract_from_document(file_path)
                all_items.extend(items)

                print(f"  Extracted: {len(items)} items")

            except (json.JSONDecodeError, ValueError) as error:
                print(f"  Invalid response: {error}")
                print("  Skipping this document.")

            except Exception as error:
                print(f"  Error: {error}")
                print("  Skipping this document.")

    # שמירת כל המידע שחולץ
    OUTPUT_FILE.write_text(
        json.dumps(all_items, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )

    print("\nExtraction completed!")
    print(f"Total items: {len(all_items)}")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    extract_structured_data()
