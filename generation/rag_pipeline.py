from pathlib import Path
import sys
import time

# Allow imports from the project root
sys.path.append(
    str(Path(__file__).parent.parent)
)

from retrieval.retriever import OlympicRetriever
from generation.llm import OlympicLLM


class OlympicRAG:

    def __init__(self):

        print("Initializing RAG system...")

        # Retriever
        self.retriever = OlympicRetriever()

        # LLM
        self.llm = OlympicLLM()

        print("RAG system initialized successfully.")

    def close(self):

        self.retriever.close()

    def build_context(self, results):

        context_parts = []

        for i, result in enumerate(
            results,
            start=1
        ):

            payload = result.payload

            content = payload["content"]

            context_parts.append(
                f"""
--- Document {i} ---

{content}
""".strip()
            )

        return "\n\n".join(context_parts)

    def create_prompt(
        self,
        query,
        context
    ):

        prompt = f"""
You are an assistant for the Indian Olympics Guide.

Answer the user's question using ONLY
the information provided in the context.

Do not use outside knowledge.

If the answer cannot be found in the
context, say:

"I don't have enough information in the provided dataset."

Be concise, accurate, and clear.

## Context:

{context}

User Question:
{query}

Answer:
"""

        return prompt

    def ask(self, query):

        start_time = time.time()

        print("\nRetrieving relevant documents...")

        # Retrieve relevant documents
        results = self.retriever.retrieve(
            query,
            top_k=5
        )

        # Build context
        context = self.build_context(results)

        # Create prompt
        prompt = self.create_prompt(
            query,
            context
        )

        # Generate answer
        answer = self.llm.generate(
            prompt
        )

        elapsed_time = time.time() - start_time

        print(
            f"Response time: {elapsed_time:.2f} seconds"
        )

        # Return both answer and retrieved documents
        return answer, results


# ============================================================
# STANDALONE TEST
# ============================================================

if __name__ == "__main__":

    rag = OlympicRAG()

    try:

        query = "Tell me about Neeraj Chopra"

        answer, results = rag.ask(query)

        print("\n==============================")
        print("FINAL ANSWER")
        print("==============================")

        print(answer)

        print("\n==============================")
        print("SOURCES")
        print("==============================")

        for i, result in enumerate(
            results,
            start=1
        ):

            metadata = result.payload["metadata"]

            print(
                f"{i}. {metadata['name']} - "
                f"{metadata['sport']} - "
                f"{metadata['home_state']}"
            )

    finally:

        rag.close()