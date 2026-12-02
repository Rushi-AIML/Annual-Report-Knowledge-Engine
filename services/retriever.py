
from services.embeddings import EmbeddingService
from services.vector_database import VectorDatabase


class Retriever:

    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.vector_database = VectorDatabase()

    def retrieve(self, question, top_k=5):

        # Convert user question into embedding
        query_embedding = (
            self.embedding_service.generate_query_embedding(
                question
            )
        )

        # Search relevant chunks in ChromaDB
        results = self.vector_database.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        return results
