
import chromadb
from config import Config


class VectorDatabase:

    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=Config.VECTOR_STORE_FOLDER
        )

        self.collection = self.client.get_or_create_collection(
            name="annual_report_knowledge",
            metadata={"hnsw:space": "cosine"}
        )

    def reset(self):
        """Remove previous report data before a new upload."""

        self.client.delete_collection(
            name="annual_report_knowledge"
        )

        self.collection = self.client.get_or_create_collection(
            name="annual_report_knowledge",
            metadata={"hnsw:space": "cosine"}
        )

    def add_chunks(self, chunks, embeddings):

        if not chunks:
            return 0

        ids = []
        documents = []
        metadatas = []

        existing_count = self.collection.count()

        for index, chunk in enumerate(chunks):

            ids.append(f"chunk_{existing_count + index}")
            documents.append(chunk["content"])

            metadatas.append({
                "page_number": int(chunk["page_number"]),
                "content_type": chunk.get("content_type", "text"),
                "table_number": int(chunk.get("table_number", 0))
            })

        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
            embeddings=embeddings
        )

        return len(chunks)

    def search(self, query_embedding, top_k=5):

        if self.collection.count() == 0:
            return []

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, self.collection.count())
        )

        retrieved_chunks = []

        for index, document in enumerate(results["documents"][0]):

            retrieved_chunks.append({
                "content": document,
                "metadata": results["metadatas"][0][index],
                "distance": results["distances"][0][index]
            })

        return retrieved_chunks
