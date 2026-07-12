from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app import gemma
from app.config import settings

app = FastAPI(title="Gemma 4 Backend", version="0.1.0")


class PromptRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="User prompt to send to Gemma 4")


class PromptResponse(BaseModel):
    response: str
    model: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/generate", response_model=PromptResponse)
def generate(request: PromptRequest) -> PromptResponse:
    try:
        text = gemma.generate(request.prompt)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Model request failed: {exc}") from exc

    return PromptResponse(response=text, model=settings.gemma_model)
