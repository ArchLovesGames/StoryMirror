# StoryMirror

StoryMirror is an offline-first, CPU-first AI reader companion that helps writers understand how their story feels to a reader.

Instead of only checking grammar, StoryMirror reads a story like a real audience member would. It helps writers hear their story aloud, identify weak spots, and receive structured reader-style feedback on flow, emotion, pacing, clarity, repetition, confusing parts, strong moments, and suggested fixes.

The app turns unstructured story text into clean structured feedback data while running locally on CPU.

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

## Project Goal

The goal of StoryMirror is to help writers see their story from the outside.

Many writers know what they want to say, but they may not know how a new reader will understand the story. StoryMirror solves this by acting like a reader and giving simple, structured feedback.

Writers can paste or upload a story, listen to an offline narration, and receive feedback that explains where the story feels slow, emotional, confusing, repetitive, or strong.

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

StoryMirror does this by converting unstructured story text into structured reader-feedback JSON.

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

StoryMirror is designed to run inference on CPU only.

No GPU, CUDA, or cloud inference is required.

### Declared Model and Runtime

- Runtime: Ollama CPU mode
- Model: `qwen2.5:1.5b`
- Text-to-speech: Offline TTS using `pyttsx3` / `eSpeak`
- Storage: SQLite
- Backend: Python + FastAPI
- Frontend: React + Vite + Tailwind CSS

The model is intentionally small so that it can run on normal laptops in CPU-only environments.

---

## Offline-First Approach

The core feature of StoryMirror works without internet.

The hackathon demo will show StoryMirror running with the network turned off.

Offline features include:

- Paste or upload story text
- Store drafts locally
- Narrate the story using offline text-to-speech
- Analyze the story using a local CPU model
- Generate reader-style structured feedback
- Display highlighted feedback inside the app
- Save feedback locally using SQLite
- Show basic CPU, memory, and inference-time metrics

No external APIs are required for the core app.

---

## MVP Features

The hackathon MVP includes:

- Paste story text
- Upload `.txt` story file
- Display story in readable format
- Read story aloud using offline text-to-speech
- Analyze story from a reader’s perspective
- Highlight confusing parts
- Highlight slow sections
- Highlight emotional peaks
- Highlight repetitive lines
- Highlight strong parts
- Show confidence scores
- Give simple suggestions for improvement
- Store drafts and feedback locally
- Show CPU, memory, and inference-time stats
- Work offline
- Run on CPU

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
- Tailwind CSS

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
│   ├── main.py
│   ├── analyzer.py
│   ├── tts.py
│   ├── database.py
│   └── metrics.py
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── docs/
│   ├── SPEC.md
│   ├── WORK_DIVISION.md
│   ├── WIREFRAME.md
│   └── sample-story.txt
├── data/
│   └── storymirror.db
├── requirements.txt
├── README.md
├── CONTRIBUTING.md
├── CHANGELOG.md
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

Install Ollama:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Pull the CPU-friendly local model:

```bash
ollama pull qwen2.5:1.5b
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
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

---

## Run Locally

Start Ollama locally:

```bash
ollama serve
```

In another terminal, start the backend:

```bash
cd storymirror
source .venv/bin/activate
uvicorn backend.main:app --reload
```

In another terminal, start the frontend:

```bash
cd storymirror/frontend
npm run dev
```

Open the app in your browser:

```text
http://localhost:5173
```

---

## Offline Demo Mode

To test StoryMirror in offline mode:

1. Install all dependencies first.
2. Pull the local model first using `ollama pull qwen2.5:1.5b`.
3. Start the app locally.
4. Turn off Wi-Fi.
5. Paste or upload a story.
6. Click `Read` to play local narration.
7. Click `Analyze` to generate reader-style feedback.
8. Confirm that structured feedback appears.
9. Open the metrics dashboard.
10. Show CPU usage, memory usage, and inference time.

Expected result:

```text
StoryMirror should work without internet after setup is complete.
```

---

## Deployment

StoryMirror is designed mainly for local offline use.

For the hackathon web/PWA demo, build the frontend locally:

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

StoryMirror does not require cloud API keys.

Optional local `.env` configuration:

```env
OLLAMA_MODEL=qwen2.5:1.5b
BACKEND_URL=http://localhost:8000
DATABASE_URL=./data/storymirror.db
OFFLINE_MODE=true
```

No `API_KEY` is required.

No external inference API is used.

---

## Demo Script

The hackathon demo will follow this flow:

1. Open StoryMirror with Wi-Fi turned off.
2. Paste a short story or chapter.
3. Click `Read` and show local narration.
4. Click `Analyze`.
5. Show reader-style feedback.
6. Show confusing, slow, emotional, repetitive, and strong sections.
7. Show confidence scores.
8. Edit a flagged line.
9. Re-run analysis.
10. Show CPU, memory, and inference-time metrics.

---

## Performance Metrics

StoryMirror will show basic local performance metrics:

- Inference time
- Narration generation time
- CPU usage
- Memory usage
- Number of sections analyzed
- Number of feedback items generated
- Confidence score per feedback item

These metrics help prove that the app is CPU-first and measurable.

---

## Two-Person Team Plan

### Person A: AI / Backend

Responsibilities:

- Set up Ollama CPU mode
- Integrate `qwen2.5:1.5b`
- Implement local text analysis pipeline
- Generate structured JSON feedback
- Integrate offline text-to-speech
- Store drafts and feedback in SQLite
- Add CPU, memory, and inference-time logging
- Ensure no cloud calls are used

### Person B: Frontend / Product

Responsibilities:

- Build paste/upload UI
- Build story display view
- Build narration controls
- Build annotated feedback view
- Build edit and accept/reject suggestion flow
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
docs/SPEC.md
docs/WORK_DIVISION.md
docs/WIREFRAME.md
docs/sample-story.txt
```

---

## Phase 2 MVP Checklist

For Phase 2, the MVP should demonstrate:

- [ ] Paste story text
- [ ] Upload `.txt` file
- [ ] Local narration
- [ ] Local AI analysis
- [ ] Structured feedback JSON
- [ ] Highlighted sections
- [ ] SQLite storage
- [ ] Offline demo
- [ ] CPU-only inference

---

## Phase 3 Repo Audit Checklist

For Phase 3, the repo should include real checks, not fake stub jobs.

Planned checks:

- [ ] Formatting check
- [ ] Lint check
- [ ] Type check
- [ ] Security scan
- [ ] Dependency check
- [ ] Unit tests
- [ ] JSON schema validation test
- [ ] Offline mode test
- [ ] CPU-only configuration check
- [ ] Pre-commit hooks
- [ ] CI pipeline on local GitLab runner
- [ ] Semantic commit validation

---

## Roadmap

### MVP

- Paste/upload story
- Local narration
- Local analysis
- Structured JSON feedback
- SQLite storage
- Feedback highlighting
- CPU and memory metrics
- Offline demo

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

No. Narration is only one part of the app. StoryMirror also gives structured reader-style feedback.

### Does StoryMirror use cloud APIs?

No. The MVP is designed to work without cloud APIs.

### Does StoryMirror need internet?

No. After setup, the core app works offline.

### Does StoryMirror need a GPU?

No. StoryMirror is designed for CPU-only inference.

### Who is this for?

StoryMirror is for writers, students, bloggers, storytellers, and content creators.

---

## Screenshots

Screenshots will be added after the MVP UI is ready.

Planned screenshots:

- Story input screen
- Narration controls
- Feedback dashboard
- Metrics dashboard

---

## Contributing

Contributions are welcome.

To contribute:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Submit a merge request.

Please follow the project code of conduct.

---

## Feedback and Support

For feedback, please open an issue in the GitLab repository:

```text
https://code.swecha.org/archishasingh/storymirror/-/issues
```

You can also contact:

```text
archisha.singh@gmail.com
```

---

## License

This project is licensed under the GNU Affero General Public License v3.0.

License: `AGPL-3.0`



