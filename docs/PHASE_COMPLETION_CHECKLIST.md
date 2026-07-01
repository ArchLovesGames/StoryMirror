# Phase Completion Checklist

## Phase 1

- README explains the idea and hackathon fit.
- Spec kit exists under `specs/001-storymirror-mvp/`.
- Issue plan includes owner, estimate, due date, labels, and acceptance criteria.
- Work division plan exists in `docs/WORK_DIVISION.md`.
- AGPL-3.0 license is included.

## Phase 2 Web App

- Public web URL is available through Vercel: `https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/`.
- GitLab Pages deployment remains configured in CI.
- GitLab `production` environment is declared in CI.
- GitLab environment URL is set to `$CI_PAGES_URL` when GitLab Pages is available.
- Submission URL uses the Vercel deployment when GitLab Pages is unavailable.
- PWA/offline frontend shell support is present.
- Paste story text works.
- Upload `.txt` works.
- Story preview preserves text.
- Local narration works through the backend.
- Local AI analysis uses Ollama CPU mode with `qwen2.5:1.5b`.
- Structured feedback JSON is rendered.
- Highlighted feedback sections are displayed.
- SQLite/local storage is used by the backend.
- Offline demo flow is documented.
- CPU-only inference is documented and preserved.

## Phase 3 Repo Audit

- README is complete.
- CONTRIBUTING is complete.
- CHANGELOG is complete.
- USER_MANUAL is complete.
- AGENTS guide is complete.
- Pre-commit hooks are configured.
- CI pipeline has real jobs.
- Formatting checks run.
- Lint checks run.
- Type checking runs.
- Coverage reporting runs.
- Security scan runs.
- Dependency audit runs.
- Secret scanning runs.
- Semantic commit guidance exists.
- Git tag `v0.1.0` is planned for release.
- GitLab project description is documented.
- At least 10 real checks run in CI.

No APK or CLI binary is required because StoryMirror is submitted as a web application.
