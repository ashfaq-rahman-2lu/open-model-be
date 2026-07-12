# Gemma 4 Backend

A minimal Python backend that accepts a user prompt and returns a response from Google's Gemma 4 model via the [Gemini API](https://ai.google.dev/gemma/docs/core/gemma_on_gemini_api).

## Setup

From the `be/` directory:

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows Git Bash
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and set your API key:

```bash
cp .env.example .env
```

Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).

3. Run the server:

```bash
uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive docs: `http://127.0.0.1:8000/docs`.

## API

**POST /generate**

Request body:

```json
{
  "prompt": "Explain quantum computing in simple terms."
}
```

Response:

```json
{
  "response": "...",
  "model": "gemma-4-26b-a4b-it"
}
```

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `GEMINI_API_KEY` | (required) | Google AI API key |
| `GEMMA_MODEL` | `gemma-4-26b-a4b-it` | Gemma 4 model ID. Also available: `gemma-4-31b-it` |

## Example

```bash
curl -X POST http://127.0.0.1:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "What is the capital of Japan?"}'
```
