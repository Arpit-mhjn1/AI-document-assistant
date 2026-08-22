# AI Document Assistant

A RAG-based AI assistant that answers questions from company documents.

🚀 **Live Demo:** https://your-render-url.onrender.com

## Features

- PDF and TXT document loading
- Text chunking
- Sentence Transformer embeddings
- ChromaDB vector database
- Retrieval-Augmented Generation (RAG)
- Ollama with Llama 3.2
- FastAPI backend
- HTML/CSS/JavaScript frontend
- Docker containerization
- Swagger API documentation

## Architecture

User
↓
Frontend
↓
FastAPI
↓
Retriever
↓
ChromaDB
↓
Relevant document chunks
↓
Ollama / Llama 3.2
↓
Answer + Sources

## Technologies

- Python
- FastAPI
- ChromaDB
- Sentence Transformers
- Ollama
- Llama 3.2
- Docker
- HTML
- CSS
- JavaScript

## Run locally with Docker

```bash
docker compose up --build
