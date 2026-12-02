from google import genai
from providers.base_provider import BaseLLMProvider


class GeminiProvider(BaseLLMProvider):

    def __init__(self, api_key, model):
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate_answer(self, prompt):

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text