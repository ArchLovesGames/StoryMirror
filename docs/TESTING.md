# StoryMirror Testing Guide

## Start Backend

From the repository root:

```bash
source .venv/bin/activate
OLLAMA_HOST=127.0.0.1:11435 OLLAMA_LLM_LIBRARY=cpu OLLAMA_NO_CLOUD=1 ollama serve
ollama pull qwen2.5:1.5b
export OLLAMA_BASE_URL=http://127.0.0.1:11435
uvicorn backend.main:app --reload
```

Backend URLs:

- App health: `http://127.0.0.1:8000/health`
- API docs: `http://127.0.0.1:8000/docs`
- Metrics: `http://127.0.0.1:8000/metrics`

The root URL `http://127.0.0.1:8000/` is expected to return `404` because the backend only exposes API routes.

## Start Frontend

In another terminal:

```bash
cd frontend
npm run dev
```

Open:

```text
http://localhost:5173
```

## Browser Flow

1. Paste story text and confirm Story Preview updates.
2. Upload a `.txt` file and confirm the textarea and Story Preview update.
3. Upload a non-`.txt` file and confirm the validation message appears.
4. Click `Analyze Story` with backend running and confirm the `Local AI mode` badge.
5. Stop backend, click `Analyze Story`, and confirm the `Mock mode` fallback badge.
6. Click `Read Story` with backend running and confirm narration status or audio path appears.
7. Confirm Metrics show backend values when backend is running and mock values when unavailable.

## Curl Checks

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/metrics
curl -X POST http://127.0.0.1:8000/analyze \
  -H 'Content-Type: application/json' \
  -d '{"story_text":"The rain sounded like old memories returning. She waited and waited."}'
curl -X POST http://127.0.0.1:8000/tts \
  -H 'Content-Type: application/json' \
  -d '{"story_text":"Hello from StoryMirror."}'
```

The `/analyze` response should show `source: "ollama"` when Ollama is running and `source: "fallback"` when the local model is unavailable.
The CPU-only check is `ollama ps`, which should show `PROCESSOR` as `CPU` or no active model while idle.

## Local Check Commands

```bash
python3 scripts/check_markdown.py
python3 scripts/check_repo_compliance.py

cd frontend
npm run lint
npm run build

cd ..
STORYMIRROR_DATA_DIR=/tmp/storymirror-test-data .venv/bin/python -m pytest tests -o cache_dir=/tmp/storymirror-pytest-cache
RUFF_CACHE_DIR=/tmp/storymirror-ruff-cache .venv/bin/ruff check backend tests
.venv/bin/black --fast --check backend tests scripts
```

## Wi-Fi Off Test

Install dependencies and pull/start the local model before turning Wi-Fi off. Then keep backend and frontend running locally, disable Wi-Fi, and repeat the browser flow. The app should continue to support paste/upload, preview, analyze fallback or local backend feedback, narration status, and metrics without cloud APIs.
