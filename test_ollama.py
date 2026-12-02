
from config import Config
from providers.provider_factory import get_llm_provider

Config.LLM_PROVIDER = "ollama"

provider = get_llm_provider()

prompt = "What is Artificial Intelligence?"

answer = provider.generate_answer(prompt)

print("\nOllama Response:")
print(answer)
