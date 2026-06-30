# Web Deployment

StoryMirror is submitted as a web application. The public deployment is the React/Vite frontend built as a static PWA and published with GitLab Pages.

## Live URL

Expected GitLab Pages URL:

```text
https://archishasingh.code.swecha.org/storymirror
```

If GitLab assigns a different Pages path, update the `pages` job environment URL in `.gitlab-ci.yml` and use the actual URL in the hackathon submission.

## Deployment Details To Paste

Use these values for the Phase 2 web application submission and GitLab Environment:

```text
Application type: Web application
Live application URL: https://archishasingh.code.swecha.org/storymirror
GitLab Environment name: production
GitLab Environment URL: https://archishasingh.code.swecha.org/storymirror
Deployment method: GitLab Pages
Project description: Offline-first, CPU-first AI reader companion that narrates and analyzes stories locally using Ollama and structured feedback JSON.
```

Reviewer note:

```text
The public URL loads the StoryMirror React/Vite PWA shell. For full Local AI mode, run Ollama CPU mode and the FastAPI backend locally; StoryMirror does not use cloud AI APIs and is designed for Wi-Fi-off demos after setup.
```

## GitLab Pages Flow

The `pages` CI job:

1. Runs `npm ci` in `frontend/`.
2. Builds the frontend with `VITE_BASE_PATH=/storymirror/ npm run build`.
3. Copies `frontend/dist` into the GitLab Pages `public/` artifact.
4. Publishes the artifact as the public web app.
5. Creates the `production` environment with the Pages URL.

## GitLab Environment

In GitLab, check:

```text
Operate -> Environments
```

Expected environment:

```text
Name: production
URL: https://archishasingh.code.swecha.org/storymirror
```

Reviewers should open the public URL to load the web app UI. The deployed frontend is the web app shell and PWA. For full local AI inference, reviewers should run the backend and Ollama locally because StoryMirror is offline-first, CPU-first, and does not use cloud AI APIs.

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
