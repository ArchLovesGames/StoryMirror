# Web Deployment

StoryMirror is submitted as a web application. The public deployment is the React/Vite frontend built as a static PWA. The current review URL is hosted on Vercel because GitLab Pages is not available on the repository, while the GitLab Pages CI job is retained for environments where Pages works.

## Live URL

Current public URL:

```text
https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/
```

Expected GitLab Pages URL when Pages is available:

```text
$CI_PAGES_URL
```

If GitLab assigns a different Pages path, use the URL shown in the Pages job or the `production` environment in GitLab. Do not rely on a hardcoded GitLab Pages URL unless the project has a confirmed custom domain.

## Deployment Details To Paste

Use these values for the Phase 2 web application submission and GitLab Environment:

```text
Application type: Web application
Live application URL: https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/
GitLab Environment name: production
GitLab Environment URL: $CI_PAGES_URL when GitLab Pages is available
Deployment method: Vercel static hosting; GitLab Pages CI job retained
Project description: Offline-first, CPU-first AI reader companion that narrates and analyzes stories locally using Ollama and structured feedback JSON.
```

Reviewer note:

```text
The public URL loads the StoryMirror React/Vite PWA shell. For full Local AI mode, run Ollama CPU mode and the FastAPI backend locally; StoryMirror does not use cloud AI APIs and is designed for Wi-Fi-off demos after setup.
```

## Vercel Flow

The root `vercel.json`:

1. Runs `npm --prefix frontend ci`.
2. Builds the frontend with `npm --prefix frontend run build`.
3. Publishes `frontend/dist`.
4. Uses the default Vite base path `/`, which matches Vercel's root deployment path.

## Phase 2 MVP Checklist

- Public web app shell is hosted at `https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/`.
- GitLab Pages deployment job is retained in CI for repositories where Pages is available.
- Paste story text works.
- Upload `.txt` file works.
- Story preview preserves paragraphs and line breaks.
- Local narration works through the backend.
- Local AI analysis uses Ollama CPU mode with `qwen2.5:1.5b`.
- Structured feedback JSON is rendered.
- Highlighted feedback sections are displayed.
- SQLite/local storage is used by the backend.
- Offline demo flow is documented.
- CPU-only inference is documented and preserved.
- Mock fallback appears when the backend is unavailable.
- Metrics cards show CPU, memory, inference timing, offline mode, and CPU-only status.

## GitLab Pages Flow

The `pages` CI job:

1. Runs `npm ci` in `frontend/`.
2. Builds the frontend with `VITE_BASE_PATH="/${CI_PROJECT_NAME}/" npm run build`.
3. Copies `frontend/dist` into the GitLab Pages `public/` artifact.
4. Publishes the artifact as the public web app.
5. Creates the `production` environment with the Pages URL.

## GitLab Environment

When GitLab Pages is available, check:

```text
Operate -> Environments
```

Expected environment:

```text
Name: production
URL: $CI_PAGES_URL
```

When GitLab Pages is unavailable, submit the Vercel public URL for review and keep the GitLab `production` environment declaration in CI for future Pages runs.

Reviewers should open the Vercel public URL to load the web app UI. The deployed frontend is the web app shell and PWA. For full local AI inference, reviewers should run the backend and Ollama locally because StoryMirror is offline-first, CPU-first, and does not use cloud AI APIs.

## PWA and Offline Behavior

After the first successful load, the service worker caches static frontend assets. The app can then reopen while offline and show the StoryMirror interface.

The service worker does not cache backend API responses. Analysis, narration, metrics, and health checks still require the local backend when running Local AI mode.

The UI displays:

- Frontend online/offline status
- Backend connected/disconnected status
- Local AI connected/disconnected status

If the public frontend cannot reach `http://localhost:8000`, it shows backend disconnected and uses fallback/demo feedback when analysis is requested.

## Full Local AI Demo

Run Ollama in CPU mode:

```bash
OLLAMA_HOST=127.0.0.1:11435 OLLAMA_LLM_LIBRARY=cpu OLLAMA_NO_CLOUD=1 ollama serve
ollama pull qwen2.5:1.5b
```

Run the backend:

```bash
source .venv/bin/activate
export OLLAMA_BASE_URL=http://127.0.0.1:11435
export OLLAMA_MODEL=qwen2.5:1.5b
python -m uvicorn backend.main:app --reload
```

Run the frontend locally if needed:

```bash
cd frontend
npm install
npm run dev -- --port 5173
```

Then turn Wi-Fi off and verify paste/upload, analysis, narration, metrics, and Local AI mode.
