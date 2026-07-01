# GitLab Submission Steps

## Copy-Ready Deployment Details

```text
Application type: Web application
Live application URL: https://storymirror-rb92dtyzw-archishasingh-5490s-projects.vercel.app/
GitLab Environment name: production
GitLab Environment URL: the GitLab Pages URL shown in the `production` environment when available
Deployment method: Vercel static hosting; GitLab Pages CI job retained
Project description: Offline-first, CPU-first AI reader companion that narrates and analyzes stories locally using Ollama and structured feedback JSON.
```

Submission note:

```text
StoryMirror is submitted as a web application. The current public frontend is hosted on Vercel as a static React/Vite PWA shell because GitLab Pages is unavailable on the repository. The GitLab Pages CI job and production environment declaration remain in place. Full local AI analysis runs on the reviewer laptop with Ollama CPU mode, qwen2.5:1.5b, and the local FastAPI backend. No cloud AI APIs or GPU/CUDA dependencies are used.
```

1. Set the GitLab project description:

   ```text
   Offline-first, CPU-first AI reader companion that narrates and analyzes stories locally using Ollama and structured feedback JSON.
   ```

2. Run the full pipeline on `main`.

3. Confirm the GitLab Pages deployment job succeeds when Pages is available for the repository.

4. Go to:

   ```text
   Operate -> Environments
   ```

5. Confirm the `production` environment exists.

6. Confirm the Environment URL is the public GitLab Pages URL shown by GitLab when Pages is available.

7. Create the release tag:

   ```bash
   git tag -a v0.1.0 -m "StoryMirror Phase 2 MVP"
   git push origin v0.1.0
   ```

8. Verify README, CONTRIBUTING, CHANGELOG, USER_MANUAL, AGENTS, and Phase docs are present.

9. Submit the live Vercel URL as the web application URL if GitLab Pages is unavailable.

10. For reviewer demos, use the Vercel public URL for the frontend shell and run local Ollama plus the backend for full Local AI mode.

No APK or CLI binary is required because StoryMirror is submitted as a web application.
