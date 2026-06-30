# Contributing

StoryMirror is maintained as an offline-first, CPU-first hackathon project.

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pre-commit install
cd frontend
npm install
```

## Before You Open a Merge Request

Run the real checks locally:

```bash
python3 scripts/check_markdown.py
python3 scripts/check_repo_compliance.py
cd frontend && npm run lint && npm run build
cd ..
STORYMIRROR_DATA_DIR=/tmp/storymirror-test-data .venv/bin/python -m pytest tests
RUFF_CACHE_DIR=/tmp/storymirror-ruff-cache .venv/bin/ruff check backend tests
.venv/bin/black --fast --check backend tests scripts
.venv/bin/bandit -r backend
.venv/bin/pip-audit --cache-dir /tmp/storymirror-pip-audit-cache -r requirements.txt
.venv/bin/pre-commit run --all-files
```

## Semantic Commits

Use semantic commit prefixes so the project history is auditable:

- `feat:` for user-facing features
- `fix:` for bug fixes
- `docs:` for documentation-only changes
- `test:` for test additions or corrections
- `chore:` for maintenance tasks
- `ci:` for pipeline and runner changes
- `refactor:` for code restructuring without behavior changes

Example:

```text
fix: preserve local AI mode for valid analyze responses
```

Automated commitlint is planned for Phase 3 after runner behavior is stable.

## Scope

Keep changes focused on StoryMirror's MVP, docs, tests, and audit readiness.
Do not add cloud APIs, GPU dependencies, accelerator-only dependencies, or deployment code that is not actually used.
