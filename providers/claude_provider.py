import anthropic

from providers.base_provider import BaseLLMProvider


class ClaudeProvider(BaseLLMProvider):

    def __init__(self, api_key, model):

        self.client = anthropic.Anthropic(
            api_key=api_key
        )

        self.model = model

    def generate_answer(self, prompt):

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return "".join(
            block.text
            for block in response.content
            if block.type == "text"
        )