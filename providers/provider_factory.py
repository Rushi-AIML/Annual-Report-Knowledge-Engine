
from config import Config


def get_llm_provider():

    provider = Config.LLM_PROVIDER

    if provider == "ollama":
        from providers.ollama_provider import OllamaProvider

        return OllamaProvider(
            Config.OLLAMA_BASE_URL,
            Config.OLLAMA_MODEL
        )

    elif provider == "openai":
        from providers.openai_provider import OpenAIProvider

        return OpenAIProvider(
            Config.OPENAI_API_KEY,
            Config.OPENAI_MODEL
        )

    elif provider == "gemini":
        from providers.gemini_provider import GeminiProvider

        return GeminiProvider(
            Config.GEMINI_API_KEY,
            Config.GEMINI_MODEL
        )

    elif provider == "claude":
        from providers.claude_provider import ClaudeProvider

        return ClaudeProvider(
            Config.ANTHROPIC_API_KEY,
            Config.CLAUDE_MODEL
        )

    else:
        raise ValueError(
            f"Unsupported LLM provider: {provider}"
        )
