# Phase 3 Audit Commands

Run these commands from the repository root unless noted.

## Frontend

```bash
cd frontend
npm install
npm run lint
npm run build
npm audit --audit-level=high
```

## Backend

```bash
cd ..
source .venv/bin/activate
pip install -r requirements.txt
black --check backend tests
ruff check backend tests
pytest
bandit -r backend
pip-audit --cache-dir /tmp/storymirror-pip-audit-cache -r requirements.txt
```

## Repository

```bash
python scripts/check_repo_compliance.py
python scripts/check_markdown.py
pre-commit run --all-files
```

If the local machine cannot write to the default pre-commit cache path, run:

```bash
PRE_COMMIT_HOME=/tmp/storymirror-pre-commit-cache pre-commit run --all-files
```

## Type Checking

Mypy is not counted as a required Phase 3 check yet because the current backend needs a focused typing pass before a strict type-check would be useful. Add a real `mypy` configuration and CI job only after annotating the backend interfaces and resolving third-party typing gaps.

## Local GitLab Runner

Run individual jobs with the shell executor:

```bash
gitlab-runner exec shell repo_compliance
gitlab-runner exec shell pre_commit
gitlab-runner exec shell frontend_lint
gitlab-runner exec shell frontend_build
gitlab-runner exec shell frontend_dependency_audit
gitlab-runner exec shell backend_install
gitlab-runner exec shell backend_format
gitlab-runner exec shell backend_lint
gitlab-runner exec shell backend_tests
gitlab-runner exec shell backend_security
gitlab-runner exec shell backend_dependency_audit
gitlab-runner exec shell documentation_audit
gitlab-runner exec shell license_audit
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
