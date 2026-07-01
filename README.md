# StoryMirror

StoryMirror is an offline-first, CPU-first AI reader companion that helps writers understand how their story feels to a reader.

Instead of only checking grammar, StoryMirror reads a story like a real audience member would. It helps writers hear their story aloud, identify weak spots, and receive structured reader-style feedback on flow, emotion, pacing, clarity, repetition, confusing parts, strong moments, and suggested fixes.

The current MVP turns pasted or uploaded story text into structured reader feedback through a local FastAPI backend, with browser-side mock feedback fallback when the backend is unavailable.

---

## One-Line Pitch

StoryMirror is an offline, CPU-optimized reading companion that narrates your story locally and converts reader-style reactions into structured, editable feedback — preserving privacy while giving writers a real first-reader perspective.

---

## Authors

- [@archishasingh](https://code.swecha.org/archishasingh)
- [@konthamsaisreeharshith99](https://code.swecha.org/konthamsaisreeharshith99)

---

## Repository

```bash
https://code.swecha.org/archishasingh/storymirror
```

---

## Phase 2 Web App Submission

StoryMirror is submitted as a web application.

- Current live URL: https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/
- GitLab Pages URL: the URL shown in the `production` environment when GitLab Pages is available
- GitLab Environment: `production`
- Environment URL location: `Operate -> Environments`
- Deployment target: static React/Vite frontend/PWA

Copy-ready deployment details:

```text
Application type: Web application
Live application URL: https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/
GitLab Environment name: production
GitLab Environment URL: the GitLab Pages URL shown in the `production` environment when available
Deployment method: Vercel static hosting; GitLab Pages CI job retained
Project description: Offline-first, CPU-first AI reader companion that narrates and analyzes stories locally using Ollama and structured feedback JSON.
```

The deployed public frontend is the web app shell. It can load as a basic PWA after the first visit and shows frontend, backend, and Local AI connection status. For full local AI inference, reviewers should run the backend and Ollama locally because StoryMirror uses CPU-first/offline inference and no cloud AI APIs.

Run Ollama in CPU mode:

```bash
OLLAMA_HOST=127.0.0.1:11435 OLLAMA_LLM_LIBRARY=cpu OLLAMA_NO_CLOUD=1 ollama serve
ollama pull qwen2.5:1.5b
```

Run the backend:

```bash
cd storymirror
source .venv/bin/activate
export OLLAMA_BASE_URL=http://127.0.0.1:11435
export OLLAMA_MODEL=qwen2.5:1.5b
python -m uvicorn backend.main:app --reload
```

Run the frontend locally:

```bash
cd frontend
npm install
npm run dev -- --port 5173
```

Offline demo:

```text
1. Load/install the PWA once.
2. Start Ollama locally.
3. Start backend locally.
4. Start/open frontend.
5. Turn off Wi-Fi.
6. Paste/upload a story.
7. Run Analyze Story.
8. Confirm Local AI mode.
9. Run narration.
10. Show metrics.
```

No APK or CLI binary is required because StoryMirror is submitted as a web application.

---

## Final Hackathon Compliance

### Phase 1 — Plan & Spec

- README with project idea
- Spec Kit setup
- Constitution
- Feature specs
- GitLab issues with assignees, estimates, and due dates
- Work-division plan
- AGPLv3 license

### Phase 2 — MVP Web App

- Web app frontend
- PWA/offline-ready frontend shell
- Local FastAPI backend
- Local AI analysis with Ollama CPU mode
- Model: `qwen2.5:1.5b`
- Local narration
- Structured feedback JSON
- SQLite/local storage
- Offline demo with Wi-Fi off
- CPU-only inference

### Phase 3 — Repo Audit

- README
- CONTRIBUTING
- USER_MANUAL
- AGENTS
- CHANGELOG
- SECURITY
- CODE_OF_CONDUCT
- `.editorconfig`
- `.env.example`
- Dockerfile
- `.dockerignore`
- pre-commit hooks
- GitLab CI pipeline
- formatting check
- lint check
- type check
- test check
- coverage check
- security scan
- secret scanning
- dependency audit
- automated changelog with git-cliff

Final GitLab metadata actions are documented in `docs/FINAL_COMPLIANCE_STEPS.md`: set the GitLab project description and create/push tag `v0.1.0`.

---

## Project Goal

The goal of StoryMirror is to help writers see their story from the outside.

Many writers know what they want to say, but they may not know how a new reader will understand the story. StoryMirror solves this by acting like a reader and giving simple, structured feedback.

Writers can paste or upload a story, request local narration, and receive feedback that explains where the story feels slow, emotional, confusing, repetitive, or strong.

---

## Why This Project Is Needed

Writers often struggle to judge their own drafts because they are too close to the story.

StoryMirror helps by giving a fresh-reader perspective.

It can help identify:

- Confusing lines
- Slow sections
- Repetitive phrases
- Unclear transitions
- Emotional peaks
- Strong story moments
- Areas that need rewriting
- Reader-style suggestions for improvement

Because everything runs locally, the writer’s draft stays private.

---

## Hackathon Fit

StoryMirror fits the CPU-first hackathon because it converts unstructured input into clean structured data.

### Hackathon Mission

The hackathon asks teams to:

> Turn unstructured input into clean structured data.
> Run inference on CPU.
> Make it work offline.

StoryMirror does this by converting unstructured story text into structured reader-feedback data. The frontend calls the local backend first and falls back to mock data if the backend is not running.

### Input

The user provides unstructured story text by:

- Pasting text into the app
- Uploading a `.txt` file

### Output

The app produces structured reader feedback, including:

- Overall reader impression
- Emotional tone
- Pacing feedback
- Strong sections
- Confusing sections
- Repetitive parts
- Suggested fixes
- Confidence scores

---

## CPU-First Approach

StoryMirror is designed for CPU-only local inference.

No GPU or cloud inference is required for the intended core app. The frontend talks to the local backend at `http://localhost:8000`.

### Model and Runtime

- Runtime: Ollama CPU mode
- Model: `qwen2.5:1.5b`
- Text-to-speech: Offline TTS using `pyttsx3` with local system TTS fallback
- Storage: SQLite
- Backend: Python + FastAPI
- Frontend: React + Vite + plain CSS

The model is intentionally small so that it can run on normal laptops in CPU-only environments. If Ollama is unavailable, the backend returns a safe fallback response with the same JSON schema.

---

## Offline-First Approach

The MVP works without cloud API calls after dependencies are installed.

The hackathon demo will show StoryMirror running with the network turned off.

Current offline-safe features include:

- Paste or upload story text
- Store drafts locally
- Read `.txt` files directly in the browser
- Preserve paragraphs and line breaks in story preview
- Analyze story using the local backend
- Fall back to mock reader feedback when the backend is unavailable
- Display structured feedback inside the app
- Show confidence labels that explain how accurate the AI thinks feedback is
- Narrate the story using offline text-to-speech
- Analyze the story using a local CPU model
- Save feedback locally using SQLite
- Show CPU, memory, TTS, and inference-time metrics

No external APIs are required for the core app.

---

## MVP Features

The current frontend MVP includes:

- Paste story text
- Upload `.txt` story file
- Display story in readable format
- Validate non-`.txt` upload attempts with a clear error
- Show file-read errors with a clear message
- Analyze story from a reader’s perspective using the local backend
- Fall back to mock feedback when the backend is unavailable
- Show confusing, slow, emotional, repetitive, and strong sections
- Show suggested fixes
- Show confidence as an accuracy scale instead of only percentages
- Store drafts in browser local storage
- Store backend drafts, feedback, narration records, and metrics in SQLite
- Show CPU, memory, TTS, and inference-time metrics
- Use plain CSS with React and Vite

---

## Feedback Schema

StoryMirror produces a strict structured JSON output.

Example:

```json
{
  "overall_impression": "The story feels emotional and reflective, but the middle section slows down.",
  "reader_profile": "general_reader",
  "confusing_sections": [
    {
      "text": "She looked at the door and remembered everything.",
      "reason": "The line is vague and does not explain what she remembered.",
      "confidence": 0.78
    }
  ],
  "slow_sections": [
    {
      "paragraph": 3,
      "reason": "The description continues for too long without action or emotional change.",
      "confidence": 0.72
    }
  ],
  "emotional_peaks": [
    {
      "paragraph": 5,
      "emotion": "sadness",
      "reason": "The character finally admits what they lost.",
      "confidence": 0.84
    }
  ],
  "repetitive_lines": [
    {
      "text": "She waited and waited.",
      "reason": "Similar waiting imagery appears multiple times.",
      "confidence": 0.69
    }
  ],
  "strong_lines": [
    {
      "text": "The rain sounded like old memories returning.",
      "reason": "The image is vivid and emotionally clear.",
      "confidence": 0.91
    }
  ],
  "suggested_fixes": [
    {
      "original": "She felt something, somehow, somewhere.",
      "suggestion": "She felt a tightness in her chest, like the room had become smaller.",
      "reason": "The revised line is more specific and emotional."
    }
  ],
  "summary": "The story has a strong emotional core, but it needs clearer transitions and tighter pacing.",
  "confidence_overall": 0.81
}
```

---

## Tech Stack

### Frontend

- React
- Vite
- Plain CSS

### Backend

- Python
- FastAPI

### Local AI Runtime

- Ollama CPU mode
- Model: `qwen2.5:1.5b`

### Text-to-Speech

- `pyttsx3`
- `eSpeak`

### Storage

- SQLite
- Local files for narration metadata and feedback JSON

---

## Project Structure

```text
storymirror/
├── backend/
│   ├── analyzer.py
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── metrics.py
│   ├── schemas.py
│   └── tts.py
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── api.js
│   │   ├── index.css
│   │   └── mockFeedback.js
│   ├── package.json
│   └── vite.config.js
├── docs/
│   ├── DEMO_SCRIPT.md
│   ├── ISSUES_PLAN.md
│   ├── PHASE_2_CHECKLIST.md
│   ├── SPEC.md
│   ├── TESTING.md
│   ├── sample-story.txt
│   └── WORK_DIVISION.md
├── scripts/
│   ├── check_markdown.py
│   └── check_repo_compliance.py
├── tests/
│   ├── test_analyze_schema.py
│   ├── test_endpoints.py
│   ├── test_health.py
│   ├── test_metrics.py
│   ├── test_offline_cpu_compliance.py
│   └── test_repo_compliance.py
├── requirements.txt
├── CONTRIBUTING.md
├── CHANGELOG.md
├── pyproject.toml
├── README.md
└── LICENSE
```

---

## Installation

Clone the project:

```bash
git clone https://code.swecha.org/archishasingh/storymirror.git
```

Go to the project directory:

```bash
cd storymirror
```

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Go to the frontend folder:

```bash
cd frontend
```

Install frontend dependencies:

```bash
npm install
```

Run local checks:

```bash
npm run lint
npm run build
```

Optional repository checks from the repo root:

```bash
python3 scripts/check_markdown.py
python3 scripts/check_repo_compliance.py
```

See `docs/TESTING.md` for the complete browser, curl, and Wi-Fi-off test flow.

---

## Run Locally

Start the backend:

```bash
uvicorn backend.main:app --reload
```

Start the frontend in another terminal:

```bash
cd frontend
npm run dev
```

Open the app in your browser:

```text
http://localhost:5173
```

Backend API docs are available at:

```text
http://127.0.0.1:8000/docs
```

The backend root URL `http://127.0.0.1:8000/` is expected to return `404`; use `/health`, `/metrics`, or `/docs` instead.

---

## Current App Flow

1. Paste story text into the textarea, or upload a `.txt` file.
2. The textarea and Story Preview update from the same story text state.
3. Paragraphs and line breaks are preserved in Story Preview.
4. Uploading a non-`.txt` file shows `Please upload a .txt file.`
5. Clicking `Analyze Story` with no text shows `Please paste or upload a story first.`
6. Clicking `Analyze Story` with text briefly shows `Analyzing story locally...`
7. The frontend tries `POST http://localhost:8000/analyze`.
8. If the backend works, backend reader feedback appears with a `Local AI mode` badge.
9. If the backend is unavailable, mock feedback appears with a `Mock mode` badge.
10. Clicking `Read Story` tries `POST http://localhost:8000/tts` and shows narration status/audio path.
11. Metrics load from `GET http://localhost:8000/metrics` and fall back to mock metrics if unavailable.
12. Confidence values are displayed as an accuracy scale such as `High confidence`, with a short explanation of how accurate the AI thinks the feedback is.

---

## Backend Endpoints

- `GET /health`
- `POST /analyze`
- `POST /tts`
- `GET /metrics`

The frontend expects backend feedback fields:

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

---

## Offline Demo Mode

To test StoryMirror in offline mode:

1. Install all dependencies first.
2. Start the frontend locally.
3. Turn off Wi-Fi.
4. Paste or upload a `.txt` story.
5. Confirm the textarea and Story Preview both update.
6. Click `Analyze Story`.
7. Confirm that structured backend feedback appears, or mock fallback appears if backend is stopped.
8. Confirm that confidence labels explain how accurate the AI thinks each item is.
9. Confirm that CPU, memory, TTS, and inference-time metrics are visible.

Expected result:

```text
StoryMirror should work without internet after setup is complete.
```

---

## Deployment

StoryMirror is designed mainly for local offline use.

To run the full local stack with real CPU inference:

```bash
OLLAMA_HOST=127.0.0.1:11435 OLLAMA_LLM_LIBRARY=cpu OLLAMA_NO_CLOUD=1 ollama serve
ollama pull qwen2.5:1.5b
export OLLAMA_BASE_URL=http://127.0.0.1:11435
uvicorn backend.main:app --reload
cd frontend
npm run dev
```

For the hackathon demo, build the frontend locally:

```bash
cd frontend
npm run build
```

Preview the production build locally:

```bash
npm run preview
```

The app can be demonstrated locally without cloud deployment.

---

## Environment Variables

StoryMirror does not require cloud credentials.

Optional local `.env` configuration:

```env
OLLAMA_BASE_URL=http://127.0.0.1:11435
OLLAMA_MODEL=qwen2.5:1.5b
OFFLINE_MODE=true
CPU_ONLY=true
DATABASE_URL=sqlite:///./data/storymirror.db
VITE_API_BASE_URL=http://localhost:8000
```

No cloud credential is required.

No external inference service is used by the current frontend.

This demo is intended to run without internet after dependencies and the local Ollama model are installed.
It is configured to use CPU inference, not GPU inference, when you start Ollama with the CPU-only command above.
The frontend calls the backend at `http://localhost:8000`.

The backend `/analyze` endpoint can be verified with:

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"story_text":"The rain sounded like old memories returning. She waited and waited."}'
```

---

## Demo Script

The hackathon demo will follow this flow:

1. Open StoryMirror with Wi-Fi turned off.
2. Paste a short story or chapter.
3. Upload a `.txt` file and show that the textarea and preview update.
4. Try a non-`.txt` file and show the validation message.
5. Click `Analyze Story`.
6. Show reader-style backend feedback.
7. Show confusing, slow, emotional, repetitive, and strong sections.
8. Show confidence scale labels and accuracy explanations.
9. Show CPU, memory, TTS, and inference-time metrics.

---

## Performance Metrics

StoryMirror shows local performance metrics:

- Offline mode readiness
- CPU-only inference readiness
- Last inference time
- Narration generation time
- CPU usage
- Memory usage
- Number of sections analyzed
- Number of feedback items generated
- Confidence scale per feedback item

These metrics help prove that the app is CPU-first and measurable.

---

## Two-Person Team Plan

### Person A: AI / Backend

Responsibilities:

- Set up local CPU inference mode
- Integrate a small local model
- Implement local text analysis pipeline
- Generate structured JSON feedback from model output
- Integrate offline text-to-speech
- Store drafts and feedback in SQLite
- Add CPU, memory, and inference-time logging
- Ensure no cloud calls are used

### Person B: Frontend / Product

Responsibilities:

- Build paste/upload UI
- Build story display view
- Build backend/mock feedback view
- Build confidence scale labels
- Build narration status controls
- Build edit and accept/reject suggestion flow later
- Build metrics dashboard
- Prepare demo story
- Prepare demo script
- Test offline mode

---

## Phase 1 Submission Checklist

For Phase 1, the repository should contain:

- [x] README with project idea
- [x] Strong copyleft license
- [x] Spec kit
- [x] Issues with assignee, estimate, and due date
- [x] Work-division plan

Recommended files:

```text
README.md
LICENSE
CONTRIBUTING.md
CHANGELOG.md
docs/SPEC.md
docs/WORK_DIVISION.md
docs/DEMO_SCRIPT.md
docs/PHASE_2_CHECKLIST.md
docs/ISSUES_PLAN.md
docs/sample-story.txt
```

---

## Phase 2 MVP Checklist

For Phase 2, the MVP should demonstrate:

- [x] Paste story text
- [x] Upload `.txt` file
- [x] Story Preview preserves paragraphs and line breaks
- [x] Non-`.txt` upload error
- [x] File-read error handling
- [x] Mock Analyze Story flow
- [x] Structured mock feedback object
- [x] Backend `/analyze` integration
- [x] Backend `/tts` integration
- [x] Backend `/metrics` integration
- [x] Confidence accuracy scale labels
- [x] Save Draft using browser local storage
- [x] Local narration endpoint
- [x] Local AI analysis endpoint with fallback
- [x] SQLite storage
- [x] Offline/CPU metrics
- [ ] Real highlighted inline story sections
- [x] End-to-end offline backend demo path
- [x] CPU-only inference path

---

## Phase 3 Repo Audit Checklist

For Phase 3, the repo should include real checks, not fake stub jobs.

Current local checks:

- [x] Frontend lint with `npm run lint`
- [x] Frontend production build with `npm run build`
- [x] Markdown check with `python3 scripts/check_markdown.py`
- [x] Offline/CPU repository compliance check with `python3 scripts/check_repo_compliance.py`
- [x] Backend tests with `pytest`
- [x] Backend lint with `ruff`
- [x] Backend format check with `black --check`
- [x] Real GitLab CI pipeline file with frontend, backend, security, and audit jobs

Planned checks:

- [ ] Backend security scan
- [ ] Backend dependency check
- [ ] JSON schema validation test
- [ ] Offline mode test
- [ ] CPU-only configuration test
- [x] GitLab CI pipeline defined in repository

---

## Roadmap

### MVP

- Paste/upload story - done
- Story preview - done
- Mock reader feedback - done
- Confidence accuracy scale - done
- Placeholder CPU and memory metrics - done
- Local narration - done
- Local analysis endpoint - done
- SQLite storage - done
- Feedback highlighting - planned
- End-to-end offline demo - ready for manual demo

### Future Improvements

- Different reader moods
- Chapter-wise feedback
- Character consistency checks
- Emotional arc visualization
- Better narration styles
- Export feedback as PDF
- Compare two story drafts
- Genre-specific feedback

---

## FAQ

### What is StoryMirror?

StoryMirror is an offline AI reader companion that narrates and analyzes stories from a reader’s perspective.

### Is this just a text-to-speech app?

No. Narration is one part of the app. StoryMirror also gives structured reader-style feedback.

### Does StoryMirror use cloud APIs?

No. The frontend and backend are designed to run locally without cloud APIs.

### Does StoryMirror need internet?

No. After dependencies and the local model are installed, the integrated demo works offline.

### Does StoryMirror need a GPU?

No. StoryMirror is designed for CPU-only inference.

### Who is this for?

StoryMirror is for writers, students, bloggers, storytellers, and content creators.

---

## Screenshots

Screenshots will be added after the MVP UI is finalized.

Planned screenshots:

- Story input screen
- Story input and preview
- Mock feedback dashboard
- Confidence scale labels
- Metrics cards

---

## Contributing

Contributions are welcome.

To contribute:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Run the local checks in `CONTRIBUTING.md`.
5. Submit a merge request.

Please follow the project code of conduct.

---

## Phase 3 Planning

Use `CONTRIBUTING.md` for local setup and checks.
Use `docs/ISSUES_PLAN.md` for the Phase 3 issue breakdown.
Open GitLab issues for bugs, docs fixes, or audit gaps.

---

## License

This project is licensed under the GNU Affero General Public License v3.0.

License: `AGPL-3.0`
