from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from src.rag.retriever import retrieve_documents
from src.rag.llm import generate_answer


app = FastAPI(
    title="AI Document Assistant",
    description="RAG-based company document assistant",
    version="1.0"
)


class QuestionRequest(BaseModel):
    question: str


# Serve frontend files
app.mount(
    "/static",
    StaticFiles(directory="frontend"),
    name="static"
)


# Home page
@app.get("/")
def home():

    return FileResponse(
        "frontend/index.html"
    )


# Ask question
@app.post("/ask")
def ask_question(request: QuestionRequest):

    query = request.question

    # Retrieve relevant documents
    results = retrieve_documents(query)

    retrieved_documents = results["documents"][0]

    context = "\n\n".join(retrieved_documents)

    # Generate answer
    answer = generate_answer(
        query,
        context
    )

    # Get sources
    sources = []

    if "metadatas" in results and results["metadatas"]:

        for source in results["metadatas"][0]:

            if source:

                filename = source.get(
                    "source",
                    "Unknown"
                )

                if filename not in sources:
                    sources.append(filename)

    return {
        "question": query,
        "answer": answer,
        "sources": sources
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "AI Document Assistant"
    }