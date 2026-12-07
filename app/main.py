
from fastapi import FastAPI

from app.routes.document import router as document_router


app = FastAPI(
    title="AI PDF Question Answering System",
    description="An AI-powered application that answers questions from PDF documents using RAG.",
    version="1.0.0"
)


app.include_router(document_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI PDF Question Answering System!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
