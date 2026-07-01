# StoryMirror Constitution

## Core Principles

### I. Local-Only Inference
All story analysis and narration must run through the local FastAPI backend and local Ollama runtime. No cloud AI APIs, remote TTS services, or external inference endpoints are allowed.

### II. CPU-First Execution
The MVP must remain usable on CPU-only hardware. Do not add GPU/CUDA dependencies or code paths that require accelerator hardware.

### III. Preserve the MVP Surface
Keep the core user workflow intact: paste story text, upload `.txt` files, preview content, analyze locally, render structured feedback, narrate locally, and show metrics.

### IV. Real Checks Only
Formatting, linting, type checking, tests, coverage, security scans, secret scanning, dependency audits, and pre-commit hooks must remain real runnable checks. Do not replace them with stubs, `echo` commands, or disabled jobs.

### V. Minimal, Auditable Changes
Prefer the smallest change that fixes the issue. Keep generated files, local caches, build output, and environment-specific data out of commits unless they are required repository artifacts.

## Technical Constraints

- Frontend: React, Vite, plain CSS.
- Backend: Python, FastAPI, SQLite/local storage.
- Model: `qwen2.5:1.5b`.
- Deployment: GitLab Pages for the public frontend shell.
- License: AGPLv3.

## Quality Gates

- Black, Ruff, mypy, pytest, pytest-cov, Bandit, pip-audit, npm audit, detect-secrets, and pre-commit must remain enabled.
- GitLab CI jobs must run real commands and remain runnable on a local GitLab runner.
- Documentation for Phase 2 web deployment and Phase 3 audit steps must stay current when behavior changes.

## Governance

This constitution governs StoryMirror implementation and audit work. If a change conflicts with these principles, the change should be rejected or revised before merge. When requirements are unclear, preserve the existing offline-first, CPU-first behavior and the current MVP workflow.

**Version**: 1.0.0 | **Ratified**: 2026-07-01 | **Last Amended**: 2026-07-01
