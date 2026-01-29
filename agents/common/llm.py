import openai

YANDEX_CLOUD_FOLDER = "b1ge776vedvkpni5j1ot"
YANDEX_CLOUD_API_KEY = "AQVN2snwNOrdnWHr9eih9_I-QCyJfJgEZTy0du_i"
YANDEX_CLOUD_MODEL = "aliceai-llm/latest"

class LLMClient:
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=YANDEX_CLOUD_API_KEY,
            base_url="https://rest-assistant.api.cloud.yandex.net/v1",
            project=YANDEX_CLOUD_FOLDER,
        )

        self.model = f"gpt://{YANDEX_CLOUD_FOLDER}/{YANDEX_CLOUD_MODEL}"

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
