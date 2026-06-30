# GitLab Submission Steps

1. Set the GitLab project description:

   ```text
   Offline-first, CPU-first AI reader companion that narrates and analyzes stories locally using Ollama and structured feedback JSON.
   ```

2. Run the full pipeline on `main`.

3. Confirm the GitLab Pages deployment job succeeds.

4. Go to:

   ```text
   Operate -> Environments
   ```

5. Confirm the `production` environment exists.

6. Confirm the Environment URL is the public GitLab Pages URL:

   ```text
   https://archishasingh.code.swecha.org/storymirror
   ```

7. Create the release tag:

   ```bash
   git tag -a v0.1.0 -m "StoryMirror Phase 2 MVP"
   git push origin v0.1.0
   ```

8. Verify README, CONTRIBUTING, CHANGELOG, USER_MANUAL, AGENTS, and Phase docs are present.

9. Submit the live GitLab Pages URL as the web application URL.

10. For reviewer demos, use the public URL for the frontend shell and run local Ollama plus the backend for full Local AI mode.

No APK or CLI binary is required because StoryMirror is submitted as a web application.
