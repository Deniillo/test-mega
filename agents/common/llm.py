import os
import openai

class LLMClient:
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=os.environ["YANDEX_CLOUD_API_KEY"],
            base_url="https://rest-assistant.api.cloud.yandex.net/v1",
            project=os.environ["YANDEX_CLOUD_FOLDER"],
        )

        self.model = f"gpt://{os.environ['YANDEX_CLOUD_FOLDER']}/{os.environ['YANDEX_CLOUD_MODEL']}"

    def complete(
        self,
        *,
        instructions: str,
        input_text: str,
        temperature: float = 0.3,
        max_tokens: int = 1000,
    ) -> str:
        response = self.client.responses.create(
            model=self.model,
            temperature=temperature,
            instructions=instructions,
            input=input_text,
            max_output_tokens=max_tokens,
        )
        return response.output_text
