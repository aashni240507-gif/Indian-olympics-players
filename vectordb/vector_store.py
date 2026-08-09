from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from pathlib import Path
import json
import sys

sys.path.append(str(Path(__file__).parent.parent))

from embeddings.embedder import OlympicEmbedder


class OlympicVectorDB:

    def __init__(self):

        self.client = QdrantClient(
            path="qdrant_storage"
        )

        self.collection_name = "indian_olympics"

    def create_collection(self):

        collections = self.client.get_collections()

        existing_collections = [
            collection.name
            for collection in collections.collections
        ]

        if self.collection_name not in existing_collections:

            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=384,
                    distance=Distance.COSINE
                )
            )

            print(
                f"Collection '{self.collection_name}' created."
            )

        else:

            print(
                f"Collection '{self.collection_name}' already exists."
            )

    def insert_documents(self, documents, embeddings):

        points = []

        for i, (document, embedding) in enumerate(
            zip(documents, embeddings)
        ):

            point = PointStruct(
                id=i,
                vector=embedding.tolist(),
                payload={
                    "content": document["content"],
                    "metadata": document["metadata"]
                }
            )

            points.append(point)

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

        print(f"Inserted {len(points)} documents into Qdrant.")


if __name__ == "__main__":

    # Load JSON documents
    data_path = (
        Path(__file__).parent.parent
        / "data"
        / "olympic_documents.json"
    )

    with open(data_path, "r", encoding="utf-8") as f:
        documents = json.load(f)

    print(f"Loaded {len(documents)} documents.")

    # Create embeddings
    embedder = OlympicEmbedder()

    print("Creating embeddings...")
    embeddings = embedder.embed_documents(documents)

    print(
        f"Created {len(embeddings)} embeddings."
    )

    # Connect to Qdrant
    vector_db = OlympicVectorDB()

    vector_db.create_collection()

    # Insert into Qdrant
    vector_db.insert_documents(
        documents,
        embeddings
    )

    print("\nVector database setup complete!")