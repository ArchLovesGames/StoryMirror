# Contributing

StoryMirror is maintained as an offline-first, CPU-first hackathon project. Keep changes focused on the working MVP, repository audit readiness, docs, tests, and local-only execution.

## Backend Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## Local Ollama Setup

```bash
ollama serve
ollama pull qwen2.5:1.5b
```

Run the backend in another terminal:

```bash
source .venv/bin/activate
uvicorn backend.main:app --reload
```

The frontend must only call the backend. Do not call Ollama or cloud AI APIs directly from the frontend.

## Tests and Checks

Run the real checks locally before opening a merge request:

```bash
python3 scripts/check_markdown.py
python3 scripts/check_repo_compliance.py
PRE_COMMIT_HOME=/tmp/storymirror-pre-commit-cache pre-commit run --all-files
```

```bash
cd frontend
npm run lint
npm run build
npm audit --audit-level=high
cd ..
```

```bash
source .venv/bin/activate
black --check backend tests scripts
ruff check backend tests scripts
mypy backend
STORYMIRROR_DATA_DIR=/tmp/storymirror-test-data pytest tests
pytest --cov=backend --cov-report=term-missing --cov-fail-under=50
bandit -r backend
detect-secrets scan --baseline .detect-secrets.baseline
pip-audit --cache-dir /tmp/storymirror-pip-audit-cache -r requirements.txt
```

## Pre-commit

Install hooks once:

```bash
source .venv/bin/activate
pre-commit install
```

Run all hooks:

```bash
PRE_COMMIT_HOME=/tmp/storymirror-pre-commit-cache pre-commit run --all-files
```

## Local CI Checks

Use the GitLab runner if installed:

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

## Branch Naming

Use short, descriptive branch names:

- `feat/local-analysis`
- `fix/ollama-response-parsing`
- `docs/offline-demo`
- `test/feedback-schema`
- `ci/phase-3-audit`
- `chore/gitignore-cleanup`

## Merge Request Expectations

- Explain the user-visible or audit-visible change.
- Link the related issue when available.
- Include the commands you ran and their result.
- Keep generated files, local databases, audio outputs, virtual environments, and `node_modules` out of commits.
- Do not add cloud APIs, GPU dependencies, accelerator-only dependencies, or deployment code that is not actually used.

## Semantic Commits

Use semantic commit prefixes so the project history is auditable:

```text
feat: add local story analysis
fix: correct Ollama response parsing
docs: update offline demo instructions
test: add feedback schema tests
ci: add backend security scan
chore: clean gitignore
refactor: simplify feedback renderer
```

Automated commitlint is planned as a Phase 3 follow-up after local runner behavior is stable.
