
from sentence_transformers import SentenceTransformer
from config import Config


class EmbeddingService:

    def __init__(self):
        self.model = SentenceTransformer(
            Config.EMBEDDING_MODEL
        )

    def generate_embeddings(self, texts):

        if not texts:
            return []

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings.tolist()

    def generate_query_embedding(self, question):

        embedding = self.model.encode(
            question,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embedding.tolist()
