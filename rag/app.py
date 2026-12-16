
import gradio as gr

from rag_workflow import RAGWorkflow


workflow = RAGWorkflow(timeout=120, verbose=True)


async def chat(message, history):
    result = await workflow.run(question=message)
    return str(result)


demo = gr.ChatInterface(
    fn=chat,
    title="Task Manager RAG Assistant",
    description="Ask questions about the Task Manager project documentation.",
    examples=[
        "Show me all warnings",
        "What technical decisions were made?",
        "Which dependencies does the project use?",
        "How is the application structured?"
    ]
)


if __name__ == "__main__":
    demo.launch()
