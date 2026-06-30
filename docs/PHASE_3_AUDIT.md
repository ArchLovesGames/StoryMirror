# Phase 3 Audit Commands

Run these commands from the repository root unless noted.

## Frontend

```bash
cd frontend
npm install
npm run lint
npm run build
npm audit --audit-level=high
cd ..
```

## Backend

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
black --check backend tests scripts
ruff check backend tests scripts
pytest
bandit -r backend
pip-audit --cache-dir /tmp/storymirror-pip-audit-cache -r requirements.txt
```

## Repository

```bash
python scripts/check_repo_compliance.py
python scripts/check_markdown.py
PRE_COMMIT_HOME=/tmp/storymirror-pre-commit-cache pre-commit run --all-files
```

## Local MVP Smoke Test

```bash
ollama serve
ollama pull qwen2.5:1.5b
uvicorn backend.main:app --reload
cd frontend
npm run dev
```

Open `http://localhost:5173`, turn Wi-Fi off after dependencies and the model are installed, paste a story, and click `Analyze Story`.

Expected result: StoryMirror runs locally, uses Ollama CPU mode through the backend, writes local SQLite data, and does not call cloud APIs.
