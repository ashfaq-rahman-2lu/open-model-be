from google import genai

from app.config import settings

_client: genai.Client | None = None


def get_client() -> genai.Client:
    global _client
    if _client is None:
        _client = genai.Client(api_key=settings.gemini_api_key)
    return _client


def generate(prompt: str) -> str:
    client = get_client()
    response = client.models.generate_content(
        model=settings.gemma_model,
        contents=prompt,
    )
    return response.text or ""
