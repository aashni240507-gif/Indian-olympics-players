from sentence_transformers import SentenceTransformer


class OlympicEmbedder:
    def __init__(self):
        print("Loading embedding model...")

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        print("Embedding model loaded successfully.")

    def embed_documents(self, documents):
        texts = [doc["content"] for doc in documents]

        embeddings = self.model.encode(
            texts,
            show_progress_bar=True
        )

        return embeddings

    def embed_query(self, query):
        embedding = self.model.encode(query)

        return embedding


if __name__ == "__main__":

    embedder = OlympicEmbedder()

    test_text = "Neeraj Chopra won Olympic gold in javelin throw."

    embedding = embedder.embed_query(test_text)

    print("\n--- EMBEDDING TEST ---")
    print("Vector dimensions:", len(embedding))
    print("First 10 values:", embedding[:10])