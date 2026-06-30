# Implementation Plan: StoryMirror MVP

## Architecture

- Frontend: React, Vite, plain CSS
- Backend: Python, FastAPI
- Local AI runtime: Ollama CPU mode
- Model: `qwen2.5:1.5b`
- Text-to-speech: local TTS through backend
- Storage: SQLite plus browser local storage
- Metrics: CPU, memory, inference time, TTS time

## Frontend Plan

- Controlled textarea for pasted story text
- `.txt` upload control
- Story Preview panel
- Analyze, Read Story, and Save Draft actions
- Structured feedback renderer
- Metrics dashboard
- Local AI/Mock mode badge

## Backend Plan

- `/health` endpoint
- `/analyze` endpoint
- `/tts` endpoint
- `/metrics` endpoint
- Ollama JSON prompt and response normalization
- SQLite persistence for drafts, feedback, narration, and metrics

## Offline Demo Plan

- Install dependencies and pull `qwen2.5:1.5b`
- Start Ollama, backend, and frontend locally
- Turn Wi-Fi off
- Paste/upload story text
- Run analysis and narration
- Show metrics and local storage behavior

## Compliance Plan

- Formatting with Black
- Linting with Ruff and ESLint
- Type checking with mypy
- Tests with pytest
- Coverage with pytest-cov
- Security scanning with Bandit and detect-secrets
- Dependency audit with pip-audit and npm audit
- Repo compliance script
- Pre-commit hooks
- Changelog check with git-cliff
