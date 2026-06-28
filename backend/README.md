# StoryMirror Backend

Offline, CPU-optimized reader-feedback engine backend.

## Quick Start

### 1. Setup Environment

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Run Backend

```bash
uvicorn backend.main:app --reload
```

Backend runs on: http://localhost:8000

API docs: http://localhost:8000/docs

The backend root path `/` intentionally returns `404`; use `/health`, `/metrics`, `/docs`, or the API endpoints below.

### 2a. Start Local AI

For real offline analysis, start Ollama first:

```bash
ollama serve
ollama pull qwen2.5:1.5b
```

StoryMirror sends `/analyze` requests to `http://localhost:11434/api/generate` using the `qwen2.5:1.5b` model.

### 3. Test Endpoints

```bash
# Health check
curl http://localhost:8000/health

# Analyze story
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"story_text":"Your story text here"}'

curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"story_text":"The rain sounded like old memories returning. She waited and waited."}'

# Get metrics
curl http://localhost:8000/metrics

# Generate local narration
curl -X POST http://localhost:8000/tts \
  -H "Content-Type: application/json" \
  -d '{"story_text":"Your story text here"}'
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | /health | Health check |
| POST | /analyze | Analyze story text |
| POST | /tts | Generate text-to-speech |
| GET | /metrics | Get system metrics |

## Features

- Offline-first design
- CPU-only inference
- SQLite storage
- Local TTS via `pyttsx3` with local system TTS fallback
- CORS enabled for frontend
- Local Ollama analysis with JSON validation and fallback behavior

## Runtime Data

By default, runtime data is written under `data/`, which is ignored by Git.

For tests or temporary runs, override it:

```bash
STORYMIRROR_DATA_DIR=/tmp/storymirror-test-data uvicorn backend.main:app --reload
```

## Testing

```bash
STORYMIRROR_DATA_DIR=/tmp/storymirror-test-data python -m pytest tests -o cache_dir=/tmp/storymirror-pytest-cache
```

## Code Quality

```bash
black backend tests
ruff check backend tests
bandit -r backend
```
