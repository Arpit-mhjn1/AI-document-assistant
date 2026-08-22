# 🤖 AI Document Assistant

An AI-powered document question-answering system built using **Retrieval-Augmented Generation (RAG)**. The application allows users to ask questions about company documents and receive relevant, context-based answers.

## 🚀 Live Demo

👉 **Live Website:** https://ai-document-assistant-di23.onrender.com/
---

## 📌 Project Overview

The **AI Document Assistant** is designed to help employees quickly find information from company policies and documents.

Instead of manually searching through documents, users can simply ask questions in natural language.

For example:

> "How many paid leave days do employees receive?"

The system searches the relevant company documents and generates an answer using the retrieved information.

---

## ✨ Features

- 📄 Ask questions about company documents
- 🔍 Retrieval-Augmented Generation (RAG)
- 🧠 Semantic search using embeddings
- 🗃️ ChromaDB vector database
- 🤖 LLM-powered answer generation using Groq
- ⚡ FastAPI backend
- 🌐 Web-based frontend
- 🐳 Dockerized application
- ☁️ Deployed on Render
- 📚 Automatic document indexing
- 🔐 API key managed using environment variables

---

## 🏗️ Architecture

```text
                    ┌─────────────────────┐
                    │      User           │
                    │  Ask a Question     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     Frontend        │
                    │    HTML / CSS / JS  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │      FastAPI        │
                    │      Backend        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    RAG Retriever    │
                    │  Semantic Search    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │      ChromaDB       │
                    │   Vector Database   │
                    └──────────┬──────────┘
                               │
                         Relevant Chunks
                               │
                               ▼
                    ┌─────────────────────┐
                    │      Groq LLM       │
                    │  Generate Answer    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Final Answer      │
                    │      to User        │
                    └─────────────────────┘
---

## 👨‍💻 Author

Mannat Sharma

B.Tech Computer Engineering Student

Interested in:

Artificial Intelligence
Generative AI
Data Analytics
Python
Machine Learning
Problem Solving
Connect with me

🔗 LinkedIn:
https://www.linkedin.com/in/mannat-sharma2027

🔗 GitHub:
https://github.com/mannats2027-png

⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

📜 License

This project is created for educational and portfolio purposes.
