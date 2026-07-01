# Phase 3 Audit Commands

Run these commands from the repository root unless noted.

## Final GitLab Metadata

Set the GitLab project description to:

```text
Offline-first, CPU-first AI reader companion that narrates and analyzes stories locally using Ollama and structured feedback JSON.
```

Create and push the release tag:

```bash
git tag -a v0.1.0 -m "StoryMirror Phase 2 MVP"
git push origin v0.1.0
```

If reviewers expect a release entry, create it from `v0.1.0` and include:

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

## Frontend

Node 22 is required for local frontend checks. On the macOS Homebrew shell runner,
prefer the installed `node@22` binary before running npm commands:

```bash
cd frontend
export PATH="/opt/homebrew/opt/node@22/bin:$PATH"
node -v
node -e "const v=process.versions.node.split('.').map(Number); if (v[0] < 22 && !(v[0] === 20 && v[1] >= 19)) { console.error('Node 20.19+ or 22.12+ required, found ' + process.version); process.exit(1); }"
npm ci
npm run lint
npm run build
npm audit --audit-level=high
```

## Backend

Python 3.11 is required for the backend validation toolchain because the pinned
formatter and audit dependencies do not install on Python 3.9.

```bash
cd ..
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
black --check backend tests
ruff check backend tests
mypy backend
pytest
pytest --cov=backend --cov-report=term-missing --cov-fail-under=50
bandit -r backend
detect-secrets scan --baseline .detect-secrets.baseline
pip-audit
```

## Repository

```bash
python scripts/check_repo_compliance.py
python scripts/check_markdown.py
pre-commit run --all-files
git-cliff --config cliff.toml --unreleased --strip header
```

If the local machine cannot write to the default pre-commit cache path, run:

```bash
PRE_COMMIT_HOME=/tmp/storymirror-pre-commit-cache pre-commit run --all-files
```

## Type Checking

Mypy is a real Phase 3 check:

```bash
mypy backend
```

Coverage is also enforced with a non-zero threshold:

```bash
pytest --cov=backend --cov-report=term-missing --cov-fail-under=50
```

## Local GitLab Runner

Run individual jobs with the shell executor.
The runner should be tagged `storymirror-shell` so GitLab does not route jobs to an unrelated Docker-based runner:

```bash
gitlab-runner exec shell repo_compliance
gitlab-runner exec shell pre_commit
gitlab-runner exec shell changelog_check
gitlab-runner exec shell frontend_lint
gitlab-runner exec shell build_frontend
gitlab-runner exec shell audit_frontend
gitlab-runner exec shell backend_install
gitlab-runner exec shell format_backend
gitlab-runner exec shell lint_backend
gitlab-runner exec shell type_check_backend
gitlab-runner exec shell test_backend
gitlab-runner exec shell coverage_backend
gitlab-runner exec shell security_bandit
gitlab-runner exec shell security_secrets
gitlab-runner exec shell dependency_audit_backend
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
