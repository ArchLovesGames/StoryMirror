# Demo Script

## Setup

1. Start the CPU-only Ollama server.
2. Start the backend with `uvicorn backend.main:app --reload`.
3. Start the frontend with `cd frontend && npm run dev`.
4. Turn Wi-Fi off before the final demo pass.

## Demo Flow

1. Paste a short story into StoryMirror.
2. Upload a `.txt` file and confirm the textarea and preview update.
3. Click `Read Story` and confirm narration status updates.
4. Click `Analyze Story` and confirm `Local AI mode` appears when Ollama is running.
5. Confirm the Reader Feedback cards show the structured JSON sections.
6. Confirm Metrics show offline mode, CPU-only inference, inference time, CPU usage, and memory usage.
7. Stop the backend and show the mock fallback behavior.

## Expected Result

The app should work locally without cloud APIs and without GPU or accelerator-only dependencies.
