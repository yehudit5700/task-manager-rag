
from structured_retriever import search_structured_data


def route_question(question):
    """
    Decide whether to use structured or semantic retrieval.
    """

    question_lower = question.lower()

    # מילות מפתח שמצביעות על חיפוש לפי סוג מידע
    structured_keywords = {
        "warning": ["warning", "warnings", "אזהרות", "מגבלות"],
        "decision": ["decision", "decisions", "החלטות"],
        "dependency": ["dependency", "dependencies", "תלויות", "ספריות"]
    }

    # בדיקה לאיזו קטגוריה השאלה מתייחסת
    for item_type, keywords in structured_keywords.items():

        if any(keyword in question_lower for keyword in keywords):
            return {
                "route": "structured",
                "item_type": item_type
            }

    # אם לא זוהתה קטגוריה, עוברים לחיפוש סמנטי
    return {
        "route": "semantic",
        "item_type": None
    }


if __name__ == "__main__":

    questions = [
        "Show me all warnings",
        "What technical decisions were made?",
        "Which dependencies does the project use?",
        "How is the application structured?"
    ]

    for question in questions:

        result = route_question(question)

        print(f"\nQuestion: {question}")
        print(f"Selected route: {result['route']}")
        print(f"Item type: {result['item_type']}")
