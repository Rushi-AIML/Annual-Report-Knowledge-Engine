
import json

from services.retriever import Retriever
from services.prompt_builder import build_prompt
from providers.provider_factory import get_llm_provider


FALLBACK_MESSAGE = (
    "Information not found in the provided document"
)


class QueryEngine:

    def __init__(self):
        self.retriever = Retriever()
        self.llm_provider = get_llm_provider()

    def ask_question(self, question):

        question = question.strip()

        if not question:
            return {
                "answer": FALLBACK_MESSAGE,
                "source_pages": [],
                "evidence": [],
                "status": "not_found"
            }

        # Step 1: Retrieve relevant PDF chunks
        retrieved_chunks = self.retriever.retrieve(
            question,
            top_k=5
        )

        if not retrieved_chunks:
            return {
                "answer": FALLBACK_MESSAGE,
                "source_pages": [],
                "evidence": [],
                "status": "not_found"
            }

        # Step 2: Prepare evidence context
        context_parts = []

        for chunk in retrieved_chunks:

            metadata = chunk["metadata"]

            context_parts.append(
                f"Page: {metadata['page_number']}\n"
                f"Content Type: {metadata['content_type']}\n"
                f"Evidence:\n{chunk['content']}"
            )

        context = "\n\n".join(context_parts)

        # Step 3: Build strict prompt
        prompt = build_prompt(
            question=question,
            context=context
        )

        # Step 4: Generate answer using Ollama
        raw_response = self.llm_provider.generate_answer(
            prompt
        )

        # Step 5: Parse JSON response
        try:
            result = json.loads(raw_response)

            answer = result.get("answer", FALLBACK_MESSAGE)

            if not isinstance(answer, str) or not answer.strip():
                raise ValueError("Invalid answer")

            if answer.strip() == FALLBACK_MESSAGE:
                return {
                    "answer": FALLBACK_MESSAGE,
                    "source_pages": [],
                    "evidence": [],
                    "status": "not_found"
                }

            # Use retrieved metadata for source pages
            source_pages = sorted({
                chunk["metadata"]["page_number"]
                for chunk in retrieved_chunks
            })

            return {
                "answer": answer,
                "source_pages": source_pages,
                "evidence": [
                    {
                        "page_number": chunk["metadata"]["page_number"],
                        "excerpt": chunk["content"]
                    }
                    for chunk in retrieved_chunks
                ],
                "status": "success"
            }

        except (json.JSONDecodeError, ValueError):
            return {
                "answer": FALLBACK_MESSAGE,
                "source_pages": [],
                "evidence": [],
                "status": "not_found"
            }
