from pathlib import Path
import sys

from qdrant_client import QdrantClient
from qdrant_client.models import Filter, FieldCondition, MatchValue

sys.path.append(str(Path(__file__).parent.parent))

from embeddings.embedder import OlympicEmbedder


class OlympicRetriever:

    def __init__(self):

        self.client = QdrantClient(
            path="qdrant_storage"
        )

        self.collection_name = "indian_olympics"

        self.embedder = OlympicEmbedder()

    def close(self):

        if self.client is not None:

            try:
                self.client.close()
            except Exception:
                pass

            self.client = None

    def semantic_search(self, query, top_k=5):

        query_embedding = self.embedder.embed_query(query)

        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_embedding.tolist(),
            limit=top_k
        ).points

        return results

    def metadata_search(self, field, value):

        results = self.client.scroll(
            collection_name=self.collection_name,

            scroll_filter=Filter(
                must=[
                    FieldCondition(
                        key=f"metadata.{field}",
                        match=MatchValue(value=value)
                    )
                ]
            ),

            limit=100,
            with_payload=True,
            with_vectors=False
        )[0]

        return results

    def retrieve(self, query, top_k=5):

        query_lower = query.lower()

        states = [
            "Haryana",
            "Telangana",
            "Punjab",
            "Andhra Pradesh",
            "Delhi",
            "Himachal Pradesh",
            "Manipur",
            "Madhya Pradesh",
            "West Bengal",
            "Karnataka"
        ]

        for state in states:

            if state.lower() in query_lower:

                if (
                    "from" in query_lower
                    or "athletes" in query_lower
                    or "players" in query_lower
                ):

                    print(
                        f"Using metadata filter: home_state = {state}"
                    )

                    return self.metadata_search(
                        "home_state",
                        state
                    )

        print("Using semantic search.")

        return self.semantic_search(
            query,
            top_k=top_k
        )


# ============================================================
# STANDALONE TEST
# ============================================================

if __name__ == "__main__":

    retriever = OlympicRetriever()

    try:

        queries = [
            "Tell me about Neeraj Chopra",
            "Which athletes are from Haryana?"
        ]

        for query in queries:

            print("\n==============================")
            print(f"Query: {query}")
            print("==============================")

            results = retriever.retrieve(query)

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

        retriever.close()
