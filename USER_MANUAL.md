# StoryMirror User Manual

StoryMirror is an offline-first, CPU-first AI reader companion for writers. It lets you paste or upload a story, narrate it locally, and receive structured reader-style feedback from a local Ollama model.

## Install Dependencies

Backend:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Frontend:

```bash
cd frontend
npm install
```

## Start Local AI

Run Ollama locally in CPU mode:

```bash
OLLAMA_HOST=127.0.0.1:11435 OLLAMA_LLM_LIBRARY=cpu OLLAMA_NO_CLOUD=1 ollama serve
```

Pull the CPU-friendly model:

```bash
ollama pull qwen2.5:1.5b
```

For the hackathon demo, StoryMirror expects Ollama at `http://127.0.0.1:11435` when `OLLAMA_BASE_URL=http://127.0.0.1:11435` is exported for the backend.

## Start StoryMirror

Backend:

```bash
source .venv/bin/activate
export OLLAMA_BASE_URL=http://127.0.0.1:11435
export OLLAMA_MODEL=qwen2.5:1.5b
python -m uvicorn backend.main:app --reload
```

Frontend:

```bash
cd frontend
npm run dev
```

Open `http://localhost:5173`.

## Analyze a Story

1. Paste text into the story input box, or upload a `.txt` file.
2. Confirm the Story Preview preserves paragraphs and line breaks.
3. Click `Analyze Story`.
4. Review the structured reader feedback sections.

## Run Narration

1. Paste or upload story text.
2. Click `Read Story`.
3. The backend requests local narration and stores narration metadata locally.

## Offline Demo

1. Install Python, Node, Ollama, dependencies, and `qwen2.5:1.5b` first.
2. Start Ollama, backend, and frontend.
3. Turn Wi-Fi off.
4. Paste or upload a `.txt` story.
5. Click `Analyze Story` and confirm local feedback appears.
6. Click `Read Story` and confirm local narration status appears.

No cloud API is required for the demo after setup.

## Troubleshooting Local AI

- If feedback shows fallback mode, run `ollama ps` and confirm `qwen2.5:1.5b` is available.
- If Ollama is not running, start it with `ollama serve`.
- If the model is missing, run `ollama pull qwen2.5:1.5b`.
- If the frontend cannot connect, confirm the backend is running on `http://localhost:8000`.
- If metrics are empty, run an analysis once and refresh `http://localhost:8000/metrics`.

## Reviewer Instructions

Open the live deployed web app:

```text
https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/
```

This is the current Vercel-hosted public URL. GitLab Pages deployment remains configured in CI for repositories where Pages is available.

Install the PWA if the browser offers the install option. After first load, the frontend shell can reopen offline from the service worker cache.

For full Local AI mode, run Ollama and the backend on the reviewer laptop:

```bash
OLLAMA_HOST=127.0.0.1:11435 OLLAMA_LLM_LIBRARY=cpu OLLAMA_NO_CLOUD=1 ollama serve
ollama pull qwen2.5:1.5b
```

```bash
source .venv/bin/activate
export OLLAMA_BASE_URL=http://127.0.0.1:11435
export OLLAMA_MODEL=qwen2.5:1.5b
python -m uvicorn backend.main:app --reload
```

Verify no cloud APIs are used by checking the README, `.env.example`, backend configuration, and repository compliance script. StoryMirror routes analysis through the local FastAPI backend and Ollama CPU mode.

To test with Wi-Fi off:

1. Load the public PWA or local frontend once.
2. Start Ollama and backend locally.
3. Turn Wi-Fi off.
4. Paste or upload a `.txt` story.
5. Click `Analyze Story`.
6. Confirm `Local AI mode` appears when the backend returns valid local feedback.
7. Click `Read Story` and confirm narration status.
8. Check the Metrics panel.

`Local AI mode` means the frontend received valid structured feedback from the local backend. `Mock/Fallback mode` means the backend request failed, the backend returned an error, or the response did not contain the required feedback fields.

## Runtime Status Notes

The public Vercel app is a static frontend shell. It shows the backend and Local AI as disconnected until the reviewer runs the FastAPI backend and Ollama locally on the same laptop.

If Wi-Fi is turned off after the first public load, the service worker can reopen the frontend shell from cache. Backend requests, narration, metrics, and Local AI feedback still require the local backend and Ollama processes to keep running.
