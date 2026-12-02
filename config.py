
import os
from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

load_dotenv(os.path.join(BASE_DIR, ".env"), override=True)


class Config:
    BASE_DIR = BASE_DIR

    UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
    EXTRACTED_FOLDER = os.path.join(BASE_DIR, "extracted_data")
    VECTOR_STORE_FOLDER = os.path.join(BASE_DIR, "vector_store")
    LOG_FOLDER = os.path.join(BASE_DIR, "logs")

    MAX_CONTENT_LENGTH = 50 * 1024 * 1024

    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama").lower()

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

    OPENAI_MODEL = os.getenv("OPENAI_MODEL")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL")
    CLAUDE_MODEL = os.getenv("CLAUDE_MODEL")

    OLLAMA_BASE_URL = os.getenv(
        "OLLAMA_BASE_URL",
        "http://localhost:11434"
    )

    OLLAMA_MODEL = os.getenv(
        "OLLAMA_MODEL",
        "llama3.2:3b"
    )

    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "development-secret"
    )

    DEBUG = os.getenv("FLASK_DEBUG", "False").lower() == "true"
