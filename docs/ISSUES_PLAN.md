# Phase 3 Issues Plan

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
