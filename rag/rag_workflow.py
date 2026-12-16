
import asyncio

from llama_index.core.workflow import (
    Workflow,
    StartEvent,
    StopEvent,
    Event,
    step
)

from router import route_question
from structured_retriever import search_structured_data
from query_engine import create_query_engine


# אירוע שמכיל את השאלה ואת החלטת הניתוב
class RouteEvent(Event):
    question: str
    route: str
    item_type: str | None = None


class RAGWorkflow(Workflow):

    # שלב 1: קבלת השאלה והחלטה לאיזה מסלול להעביר אותה
    @step
    async def route_question_step(self, ev: StartEvent) -> RouteEvent:

        question = ev.get("question")

        route_info = route_question(question)

        print(f"Selected route: {route_info['route']}")

        return RouteEvent(
            question=question,
            route=route_info["route"],
            item_type=route_info["item_type"]
        )

    # שלב 2: חיפוש במידע המובנה
    @step
    async def structured_retrieval(self, ev: RouteEvent) -> StopEvent | None:

        if ev.route != "structured":
            return None

        results = search_structured_data(
            query=ev.question,
            item_type=ev.item_type
        )

        if not results:
            answer = "No matching structured information was found."
        else:
            answer_parts = []

            for item in results[:10]:
                answer_parts.append(
                    f"Type: {item['type']}\n"
                    f"Description: {item['description']}\n"
                    f"Source: {item['source_file']}\n"
                    f"Location: {item['location']}"
                )

            answer = "\n\n".join(answer_parts)

        return StopEvent(result=answer)

    # שלב 3: חיפוש סמנטי
    @step
    async def semantic_retrieval(self, ev: RouteEvent) -> StopEvent | None:

        if ev.route != "semantic":
            return None

        engine = create_query_engine()
        response = engine.query(ev.question)

        return StopEvent(result=str(response))


async def main():

    workflow = RAGWorkflow(timeout=120, verbose=True)

    questions = [
        "Show me all warnings",
        "How is the application structured?"
    ]

    for question in questions:

        print("\n" + "=" * 60)
        print(f"Question: {question}")
        print("=" * 60)

        result = await workflow.run(question=question)

        print("\nAnswer:\n")
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
