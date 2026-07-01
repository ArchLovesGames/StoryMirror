# Work Division

## Frontend

- Build the React and Vite interface for story input, upload, preview, feedback, and metrics.
- Keep styling in plain CSS.
- Maintain `npm run lint` and `npm run build`.

## Backend

- Implement the FastAPI service when backend work begins.
- Keep inference local and CPU-compatible.
- Add backend tests under `backend/tests/`.
- Maintain Python lint, format, security, dependency, and test checks.

## Local AI Runtime

- Configure the local model runtime for CPU mode.
- Avoid cloud inference and external API keys.
- Document model setup for the hackathon demo.

## Storage and Offline Demo

- Use SQLite or local browser storage for MVP data.
- Verify the demo can run without internet access after dependencies and models are installed.

## CI and Audit

- Keep GitLab CI jobs meaningful and non-stubbed.
- Maintain repository compliance checks for AGPL licensing, docs, offline-first language, CPU-first language, no committed `.env` files, no cloud API use, and no accelerator-only requirements.

## Phase 3 Issue Breakdown

| Issue title | Owner | Estimate | Due date | Label | Acceptance criteria |
|---|---|---:|---|---|---|
| Frontend lint and build checks | Frontend | 1 day | 2026-07-02 | `ci`, `frontend` | `npm run lint` and `npm run build` pass in CI and locally. |
| Backend format checks | Backend | 1 day | 2026-07-02 | `ci`, `backend` | `black --check` and `ruff check` pass on backend code. |
| Backend tests | Backend | 1 day | 2026-07-03 | `ci`, `backend`, `tests` | Pytest passes with deterministic local-only tests. |
| JSON schema validation test | Backend | 1 day | 2026-07-03 | `ci`, `backend`, `schema` | `/analyze` response validates against the StoryFeedback schema. |
| Offline mode compliance test | Repo | 1 day | 2026-07-03 | `ci`, `compliance` | Compliance script catches cloud/offline regressions. |
| CPU-only compliance test | Repo | 1 day | 2026-07-03 | `ci`, `compliance` | Compliance script catches accelerator-only regressions. |
| Security scan | Backend | 1 day | 2026-07-04 | `ci`, `security` | Bandit or equivalent runs in CI and reports findings. |
| Dependency audit | Repo | 1 day | 2026-07-04 | `ci`, `security` | Dependency audit runs in CI and is documented. |
| Documentation audit | Docs | 1 day | 2026-07-04 | `ci`, `docs` | Required docs exist and link correctly. |
| License audit | Repo | 1 day | 2026-07-04 | `ci`, `license` | AGPL-3.0 is present in LICENSE and README references it. |
| CI pipeline validation | Repo | 1 day | 2026-07-05 | `ci`, `audit` | `.gitlab-ci.yml` contains only real commands and no stub jobs. |
