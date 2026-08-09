# 🏅 Indian Olympics Guide

A Retrieval-Augmented Generation (RAG) application that answers questions about Indian Olympic athletes using a structured Olympic dataset.

The system combines **semantic search, metadata filtering, vector retrieval, and an LLM** to provide concise answers grounded in the provided dataset.

## 🚀 Features

- 🔎 Semantic search for athlete-related questions
- 📍 Metadata-based filtering by home state
- 🧠 Retrieval-Augmented Generation using Groq
- 🗄️ Local Qdrant vector database
- 🤗 Sentence Transformers embeddings
- 📊 Retrieval evaluation
- ⚡ Response-time measurement
- 💬 Interactive Streamlit interface
- 🏅 Athlete Explorer with state and sport filters
- 🔐 API key protected using `.env`

## 🏗️ System Architecture

```text
Indian Olympic Dataset (Excel)
            │
            ▼
      Data Ingestion
      Pandas / OpenPyXL
            │
            ▼
    Document Creation
            │
            ▼
   Sentence Transformers
   all-MiniLM-L6-v2
            │
            ▼
      Qdrant Vector DB
            │
            ▼
     ┌──────────────────┐
     │ Retrieval Layer   │
     │                  │
     │ Semantic Search   │
     │        +         │
     │ Metadata Filter  │
     └────────┬─────────┘
              │
              ▼
       Retrieved Context
              │
              ▼
          Groq LLM
              │
              ▼
        RAG Response
              │
              ▼
        Streamlit UI