
from router import route_question
from structured_retriever import search_structured_data
from query_engine import create_query_engine


# יצירת מנוע החיפוש הסמנטי
semantic_engine = None


def get_semantic_engine():
    """
    Create the semantic engine only when it is needed.
    """
    global semantic_engine

    if semantic_engine is None:
        semantic_engine = create_query_engine()

    return semantic_engine


def run_pipeline(question):
    """
    Route the question to the appropriate retrieval system.
    """

    # שלב 1: החלטה לאיזה מנגנון להפנות את השאלה
    route = route_question(question)

    print(f"Selected route: {route['route']}")

    # שלב 2: חיפוש במידע המובנה
    if route["route"] == "structured":

        results = search_structured_data(
            query=question,
            item_type=route["item_type"]
        )

        if not results:
            return "No matching structured information was found."

        # בניית תשובה מתוך הפריטים שנמצאו
        answer = []

        for item in results[:10]:
            answer.append(
                f"Type: {item['type']}\n"
                f"Description: {item['description']}\n"
                f"Source: {item['source_file']}\n"
                f"Location: {item['location']}"
            )

        return "\n\n".join(answer)

    # שלב 3: חיפוש סמנטי ב-Pinecone
    else:

        engine = get_semantic_engine()
        response = engine.query(question)

        return str(response)


if __name__ == "__main__":

    questions = [
        "Show me all warnings",
        "What technical decisions were made?",
        "Which dependencies does the project use?",
        "How is the application structured?"
    ]

    for question in questions:

        print("\n" + "=" * 60)
        print(f"Question: {question}")
        print("=" * 60)

        answer = run_pipeline(question)

        print("\nAnswer:\n")
        print(answer)
