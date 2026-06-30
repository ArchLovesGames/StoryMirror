# Agents Guide

This file defines responsibilities and rules for future human and AI coding agents working on StoryMirror.

## Product and Frontend Agent

- Preserve paste, `.txt` upload, Story Preview, feedback display, narration controls, and metrics.
- Keep the frontend in React, Vite, and plain CSS.
- Call only the local backend from the frontend.
- Do not add Tailwind or cloud client SDKs.
- Do not remove PWA support, service worker registration, manifest, or offline status UI.
- Do not break GitLab Pages deployment or the public web app shell.

## Backend and Local AI Agent

- Preserve FastAPI endpoints for `/health`, `/analyze`, `/tts`, and `/metrics`.
- Keep local AI routed through Ollama CPU mode.
- Keep `qwen2.5:1.5b` as the declared MVP model.
- Keep SQLite/local storage behavior.
- Keep local narration support.

## Compliance and Audit Agent

- Keep CI jobs real and runnable on a local GitLab runner.
- Keep tests meaningful; do not add `assert True` placeholder tests.
- Keep security, lint, format, type-check, coverage, dependency audit, and pre-commit checks real.
- Keep generated files and local data out of commits.
- Keep Phase 2 web deployment docs and Phase 3 audit docs current.

## Non-Negotiable Rules

- No cloud AI APIs.
- No GPU/CUDA dependencies.
- No fake tests.
- No fake CI jobs.
- No disabled audit jobs.
- No `allow_failure` for core checks.
- No replacement of local AI with cloud AI.
- No removal of GitLab Pages deployment.
- No removal of Phase 2 or Phase 3 documentation.
- Preserve offline-first and CPU-first behavior.
