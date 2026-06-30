# Security Policy

## Supported Version

The Phase 3 audit covers the StoryMirror `0.1.0` MVP.

## Responsible Disclosure

Report vulnerabilities privately to the project maintainer through the GitLab project issue tracker using a confidential issue when available.

Include:

- A clear description of the issue
- Steps to reproduce
- Affected files or endpoints
- Any suggested mitigation

## Secrets Policy

- Do not commit `.env` files.
- Do not commit API keys, tokens, credentials, or private keys.
- Use `.env.example` for safe local defaults only.
- Run `detect-secrets` and pre-commit before opening merge requests.

## Local AI and Privacy

StoryMirror is designed to run locally. Story text should stay on the user's machine and be sent only to the local backend and local Ollama runtime.

The MVP must not add cloud AI APIs or remote text-to-speech providers.
