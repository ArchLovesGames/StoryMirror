# Feature Specification: StoryMirror MVP

## Goal

StoryMirror helps writers understand how their draft reads to a general reader while keeping the full workflow local, offline-first, and CPU-first.

## User Workflows

- Paste story text into the browser.
- Upload a `.txt` file and load it into the editor.
- Preview story text with paragraphs and line breaks preserved.
- Request local narration through the backend.
- Request local AI analysis through the backend.
- Review structured reader feedback JSON rendered as readable sections.
- Review highlighted feedback sections for confusing, slow, emotional, repetitive, and strong passages.
- Store drafts, feedback, narration metadata, and metrics in SQLite/local storage.
- Demo the app with Wi-Fi off after dependencies and model files are installed.

## Functional Requirements

- The frontend accepts pasted story text.
- The frontend accepts `.txt` uploads only.
- The frontend calls `POST /analyze` with `story_text`.
- The backend analyzes through Ollama CPU mode using `qwen2.5:1.5b`.
- The backend returns structured feedback fields:
  - `overall_impression`
  - `reader_profile`
  - `confusing_sections`
  - `slow_sections`
  - `emotional_peaks`
  - `repetitive_lines`
  - `strong_lines`
  - `suggested_fixes`
  - `summary`
  - `confidence_overall`
- The backend exposes local narration through `POST /tts`.
- The backend exposes local runtime metrics through `GET /metrics`.
- The app stores local data in SQLite and browser local storage.

## Non-Functional Requirements

- No cloud AI APIs.
- No GPU/CUDA dependency.
- CPU-only inference path must be preserved.
- Offline demo must work after setup.
- CI checks must be real and runnable on a local GitLab runner.
