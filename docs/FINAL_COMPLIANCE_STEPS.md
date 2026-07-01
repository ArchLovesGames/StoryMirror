# Final Compliance Steps

StoryMirror is repository-ready for the Phase 3 audit. The remaining 100% compliance items are GitLab metadata actions that must be visible in the GitLab project.

## Current Web Deployment

Use this public web URL for review while GitLab Pages is unavailable:

```text
https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/
```

Deployment method:

```text
Vercel static hosting for the current public URL; GitLab Pages CI job retained for repositories where Pages is available.
```

The public URL loads the React/Vite PWA shell. Full Local AI mode still runs on the reviewer laptop through Ollama CPU mode and the local FastAPI backend. StoryMirror does not use cloud AI APIs.

## Required Manual GitLab Actions for 100%

### 1. Set GitLab Project Description

Go to:

```text
GitLab Project -> Settings -> General -> Project description
```

Set description to:

```text
Offline-first, CPU-first AI reader companion that narrates and analyzes stories locally using Ollama and structured feedback JSON.
```

Save changes.

### 2. Create and Push Git Tag

Run from repo root:

```bash
git tag -a v0.1.0 -m "StoryMirror Phase 2 MVP"
git push origin v0.1.0
```

Then confirm in GitLab:

```text
Code -> Tags
```

The tag `v0.1.0` should be visible.

### 3. Optional Release

If releases are expected by the reviewers, create a GitLab Release from tag `v0.1.0` with notes:

```text
StoryMirror Phase 2 MVP:
- Offline-first web app/PWA shell
- Local AI analysis using Ollama CPU mode with qwen2.5:1.5b
- Local narration
- Structured reader-feedback JSON
- SQLite/local storage
- Phase 3 repo audit checks
- Current public web URL: https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/
```

## Local Verification Commands

Repo:

```bash
python scripts/check_repo_compliance.py
pre-commit run --all-files
```

Backend:

```bash
source .venv/bin/activate
pip install -r requirements.txt
black --check backend tests
ruff check backend tests
mypy backend
pytest
pytest --cov=backend --cov-report=term-missing --cov-fail-under=50
bandit -r backend
pip-audit
```

Frontend:

```bash
cd frontend
npm ci
npm run lint
npm run build
npm audit --audit-level=high
cd ..
```

Changelog:

```bash
git-cliff --config cliff.toml --unreleased --strip header
```
