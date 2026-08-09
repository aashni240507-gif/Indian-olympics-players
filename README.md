# 🏅 Indian Olympics Guide — RAG

A Retrieval-Augmented Generation (RAG) application that provides
information about Indian Olympic athletes using a structured Olympic
dataset.

## 🎯 Problem Statement

Build an Indian Olympics Guide that can answer questions about India's
Olympic athletes, their sports, events, medals, and home states.

Example questions:

- Who won India's first individual Olympic gold?
- Tell me about Neeraj Chopra.
- Tell me about P. V. Sindhu.
- Which athletes are from Haryana?
- Who is a badminton player from Telangana?

---

## 🏗️ Architecture

```text
Indian_Olympic_Players.xlsx
            ↓
      Data Ingestion
      Pandas + OpenPyXL
            ↓
     Document Creation
            ↓
   Sentence Transformers
    all-MiniLM-L6-v2
            ↓
       Embeddings
            ↓
        Qdrant
     Vector Database
            ↓
      User Question
            ↓
   ┌───────────────────┐
   │ Retrieval System  │
   └───────────────────┘
       ↓           ↓
 Semantic Search   Metadata Filter
       ↓           ↓
       └─────┬─────┘
             ↓
       Retrieved Context
             ↓
        Groq LLM
             ↓
       Final Answer
             ↓
       Streamlit UI