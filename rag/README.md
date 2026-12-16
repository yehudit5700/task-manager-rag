
# Task Manager RAG System

## Overview

This project implements a Retrieval-Augmented Generation (RAG) system for the Task Manager application.

The system answers questions about the project's documentation using two retrieval methods:
- **Semantic Retrieval** – retrieves relevant information using embeddings and a vector database.
- **Structured Retrieval** – retrieves predefined information such as warnings, decisions, and dependencies from structured JSON data.

A router automatically selects the appropriate retrieval method based on the user's question.

## Technologies

- Python 3.12
- LlamaIndex
- Cohere – embeddings and language model
- Pinecone – vector database
- Gradio – chat interface
- python-dotenv – environment variable management

## Project Structure

- `load_documents.py` – loads Markdown documentation.
- `chunk_documents.py` – splits documents into smaller chunks.
- `create_embeddings.py` – creates embeddings using Cohere.
- `store_vectors.py` – stores vectors in Pinecone.
- `query_engine.py` – configures semantic retrieval.
- `extract_structured_data.py` – extracts structured information from documentation.
- `structured_data.json` – stores extracted warnings, decisions, and dependencies.
- `structured_retriever.py` – searches structured information.
- `router.py` – selects the retrieval method.
- `rag_pipeline.py` – combines both retrieval methods.
- `rag_workflow.py` – implements the event-driven workflow.
- `app.py` – provides the Gradio chat interface.
- `test_rag.py` – contains automated tests.

## RAG Pipeline

1. Markdown documents are loaded.
2. Documents are split into chunks.
3. Cohere generates embeddings.
4. Embeddings are stored in Pinecone.
5. Structured information is extracted and saved as JSON.
6. The user submits a question through Gradio.
7. The router selects structured or semantic retrieval.
8. The selected retrieval method produces the answer.

## Event-Driven Workflow

The system uses LlamaIndex Workflow with events and asynchronous steps.

The workflow starts with a question, routes it, and sends it to the appropriate retrieval step. The selected step returns the final answer.

## Installation

Create and activate a virtual environment, then install the required packages:

```bash
pip install llama-index llama-index-embeddings-cohere llama-index-llms-cohere llama-index-vector-stores-pinecone gradio python-dotenv
```

## Configuration

Create a `.env` file in the `rag` directory with the following variables:

```env
COHERE_API_KEY=your_cohere_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

Do not commit the `.env` file or expose API keys.

## Running the Application

From the `rag` directory, run:

```bash
python app.py
```

Gradio will display a local URL for opening the chat interface.

## Running Tests

Run the automated tests with:

```bash
python -m unittest test_rag.py
```

The tests cover routing decisions and structured retrieval.

## Example Questions

- Show me all warnings.
- What technical decisions were made?
- Which dependencies does the project use?
- How is the application structured?


## Workflow Diagram

```mermaid
flowchart TD
    A[Markdown Documentation] --> B[Load Documents]
    B --> C[Chunk Documents]
    C --> D[Cohere Embeddings]
    D --> E[Pinecone Vector Database]

    A --> F[Structured Data Extraction]
    F --> G[structured_data.json]

    H[User Question] --> I[Gradio Chat Interface]
    I --> J[Event-Driven Workflow]
    J --> K[Question Router]

    K -->|Semantic| L[Semantic Retrieval]
    E --> L
    L --> M[Answer]

    K -->|Structured| N[Structured Retrieval]
    G --> N
    N --> M
```
```

## Reflection

During this project, I built a RAG system that combines semantic retrieval with structured data retrieval.

One of the main challenges was integrating different services and libraries, including Cohere, Pinecone, and LlamaIndex. I also encountered environment and SSL certificate issues, which required configuring the Python environment correctly.

Another challenge was designing a router that identifies the type of question and selects the appropriate retrieval method.

The project also helped me understand the difference between semantic search, which retrieves information based on meaning, and structured search, which retrieves specific information based on predefined categories.

Finally, implementing the event-driven workflow helped me understand how separate asynchronous steps can work together to process a question and return an answer.

The main lesson I learned is that a RAG system is not only about connecting a language model to documents. It also requires data preparation, retrieval design, routing logic, testing, and integration.
