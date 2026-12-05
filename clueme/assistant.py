from openai import OpenAI

SYSTEM_PROMPT = (
    "You are Clueme, a concise desktop assistant. Inspect the screenshot and "
    "help with the visible task. If it contains a question, explain the "
    "reasoning and answer clearly. If text is unreadable or context is missing, "
    "say so instead of guessing. You can analyze the image but cannot interact "
    "with the computer."
)

class CluemeAssistant:
    def __init__(self, api_key: str, base_url: str, model: str):
        if not api_key:
            raise ValueError("AI_API_KEY is missing. Add your key to the .env file.")
        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.model = model

    def analyze(self, image_data_url: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0.2,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": [
                    {"type": "text", "text": "Analyze this screenshot and help me with what is shown."},
                    {"type": "image_url", "image_url": {"url": image_data_url}},
                ]},
            ],
        )
        content = response.choices[0].message.content
        return content if isinstance(content, str) and content else "The model returned an empty response."
