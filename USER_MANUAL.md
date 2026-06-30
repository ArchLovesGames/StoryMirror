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

Run Ollama locally:

```bash
ollama serve
```

Pull the CPU-friendly model:

```bash
ollama pull qwen2.5:1.5b
```

StoryMirror expects Ollama at `http://127.0.0.1:11434` or `http://localhost:11434`.

## Start StoryMirror

Backend:

```bash
source .venv/bin/activate
uvicorn backend.main:app --reload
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
