# StoryMirror Frontend

React + Vite frontend for the StoryMirror offline-first reader companion.

## Run

```bash
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

The frontend calls the local backend at:

- `POST http://localhost:8000/analyze`
- `POST http://localhost:8000/tts`
- `GET http://localhost:8000/metrics`

To run the backend with local AI analysis:

```bash
ollama serve
ollama pull qwen2.5:1.5b
uvicorn backend.main:app --reload
```

## Behavior

- Paste story text into the controlled textarea.
- Upload `.txt` files directly in the browser.
- Preserve line breaks and paragraphs in Story Preview.
- Analyze with backend feedback when available.
- Fall back to mock feedback when the backend is unavailable.
- Show `Local AI mode` or `Mock mode` badges.
- Request narration through backend `/tts`.
- Show backend metrics or mock fallback metrics.
- Use local Ollama feedback when available and show mock fallback when it is not.

## Checks

```bash
npm run lint
npm run build
```

No Tailwind is used; styling is plain CSS.
