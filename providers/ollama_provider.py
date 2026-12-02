
import requests
from providers.base_provider import BaseLLMProvider


class OllamaProvider(BaseLLMProvider):

    def __init__(self, base_url, model):
        self.base_url = base_url.rstrip("/")
        self.model = model

    def generate_answer(self, prompt):
        url = f"{self.base_url}/api/generate"

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        try:
            response = requests.post(
                url,
                json=payload,
                timeout=180
            )
            response.raise_for_status()

            result = response.json()
            return result.get("response", "").strip()

        except requests.RequestException as error:
            raise RuntimeError(
                f"Ollama request failed: {error}"
            )
