from openai import OpenAI
from providers.base_provider import BaseLLMProvider


class OpenAIProvider(BaseLLMProvider):

    def __init__(self, api_key, model):
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def generate_answer(self, prompt):

        response = self.client.responses.create(
            model=self.model,
            input=prompt
        )

        return response.output_text