import subprocess
import sys
from pathlib import Path

SCRIPT_PATH = (
    Path(__file__).resolve().parents[1] / "scripts" / "check_repo_compliance.py"
)


def write_clean_repo(root: Path) -> None:
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "frontend").mkdir(parents=True, exist_ok=True)

    (root / "README.md").write_text(
        "\n".join(
            [
                "# StoryMirror",
                "",
                "StoryMirror is an offline-first, CPU-first reader companion.",
                "It uses local inference with Ollama and qwen2.5:1.5b.",
                "License: AGPL-3.0",
            ]
        ),
        encoding="utf-8",
    )
    (root / "LICENSE").write_text(
        "GNU AFFERO GENERAL PUBLIC LICENSE Version 3, 19 November 2007",
        encoding="utf-8",
    )
    (root / "CONTRIBUTING.md").write_text("# Contributing\n", encoding="utf-8")
    (root / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")
    (root / "USER_MANUAL.md").write_text("# User Manual\n", encoding="utf-8")
    (root / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (root / "SECURITY.md").write_text("# Security\n", encoding="utf-8")
    (root / "CODE_OF_CONDUCT.md").write_text("# Code of Conduct\n", encoding="utf-8")
    (root / ".editorconfig").write_text("root = true\n", encoding="utf-8")
    (root / ".env.example").write_text("OLLAMA_MODEL=qwen2.5:1.5b\n", encoding="utf-8")
    (root / "Dockerfile").write_text("FROM python:3.11-slim\n", encoding="utf-8")
    (root / ".dockerignore").write_text(".venv/\n", encoding="utf-8")
    (root / "cliff.toml").write_text("[git]\n", encoding="utf-8")
    (root / ".gitlab-ci.yml").write_text(
        "\n".join(
            [
                "stages: [format, lint, type_check, test, coverage, security, compliance, deploy]",
                "repo_compliance:",
                "  script:",
                "    - python3 scripts/check_repo_compliance.py",
                "frontend_install:",
                "  script:",
                "    - cd frontend",
                "    - npm ci",
                "frontend_lint:",
                "  script:",
                "    - cd frontend",
                "    - npm ci",
                "    - npm run lint",
                "frontend_build:",
                "  script:",
                "    - cd frontend",
                "    - npm ci",
                "    - npm run build",
                "frontend_dependency_audit:",
                "  script:",
                "    - cd frontend",
                "    - npm ci",
                "    - npm audit --audit-level=high",
                "backend_lint:",
                "  script:",
                "    - ruff check backend tests",
                "backend_format:",
                "  script:",
                "    - black --check backend tests scripts",
                "type_check_backend:",
                "  script:",
                "    - mypy backend",
                "backend_tests:",
                "  script:",
                "    - pytest tests",
                "coverage_backend:",
                "  script:",
                "    - pytest --cov=backend",
                "backend_schema_test:",
                "  script:",
                "    - pytest tests/test_analyze_schema.py",
                "backend_security:",
                "  script:",
                "    - bandit -r backend",
                "security_secrets:",
                "  script:",
                "    - detect-secrets scan --baseline .detect-secrets.baseline",
                "backend_dependency_audit:",
                "  script:",
                "    - pip-audit -r requirements.txt",
                "pre_commit:",
                "  script:",
                "    - pre-commit run --all-files",
                "changelog_check:",
                "  script:",
                "    - git-cliff --config cliff.toml --unreleased --strip header",
                "pages:",
                "  stage: deploy",
                "  script:",
                "    - cd frontend",
                "    - npm ci",
                "    - VITE_BASE_PATH=/storymirror/ npm run build",
                "    - cd ..",
                "    - mkdir public",
                "    - cp -r frontend/dist/. public/",
                "  artifacts:",
                "    paths:",
                "      - public",
                "  environment:",
                "    name: production",
                "    url: https://archishasingh.code.swecha.org/storymirror",
            ]
        ),
        encoding="utf-8",
    )
    (root / "requirements.txt").write_text(
        "fastapi\nuvicorn\npydantic\n", encoding="utf-8"
    )
    (root / "frontend" / "package.json").write_text(
        '{"scripts":{"dev":"vite","build":"vite build","lint":"eslint ."}}',
        encoding="utf-8",
    )
    (root / "docs" / "WORK_DIVISION.md").write_text(
        "# Work Division\n", encoding="utf-8"
    )
    (root / "docs" / "SPEC.md").write_text(
        "# StoryMirror Specification\n", encoding="utf-8"
    )
    (root / "docs" / "DEMO_SCRIPT.md").write_text("# Demo Script\n", encoding="utf-8")
    (root / "docs" / "PHASE_2_CHECKLIST.md").write_text(
        "# Phase 2 MVP Checklist\n", encoding="utf-8"
    )
    (root / "docs" / "PHASE_3_AUDIT.md").write_text(
        "# Phase 3 Audit Commands\n", encoding="utf-8"
    )
    (root / "docs" / "PHASE_COMPLETION_CHECKLIST.md").write_text(
        "# Phase Completion Checklist\n", encoding="utf-8"
    )
    (root / "docs" / "WEB_DEPLOYMENT.md").write_text(
        "# Web Deployment\n", encoding="utf-8"
    )
    (root / "docs" / "GITLAB_SUBMISSION_STEPS.md").write_text(
        "# GitLab Submission Steps\n", encoding="utf-8"
    )
    (root / "docs" / "FINAL_COMPLIANCE_STEPS.md").write_text(
        "# Final Compliance Steps\n", encoding="utf-8"
    )
    (root / "docs" / "ISSUES_PLAN.md").write_text(
        "# Phase 3 Issues Plan\n", encoding="utf-8"
    )
    (root / "docs" / "sample-story.txt").write_text(
        "The rain sounded like old memories returning.\n", encoding="utf-8"
    )
    (root / ".pre-commit-config.yaml").write_text(
        "repos:\n  - repo: local\n    hooks:\n      - id: mypy\n      - id: detect-secrets\n      - id: bandit\n",
        encoding="utf-8",
    )
    (root / "specs" / "001-storymirror-mvp").mkdir(parents=True, exist_ok=True)
    (root / "specs" / "001-storymirror-mvp" / "spec.md").write_text(
        "# Spec\n", encoding="utf-8"
    )
    (root / "specs" / "001-storymirror-mvp" / "plan.md").write_text(
        "# Plan\n", encoding="utf-8"
    )
    (root / "specs" / "001-storymirror-mvp" / "tasks.md").write_text(
        "# Tasks\n", encoding="utf-8"
    )


def run_compliance(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT_PATH), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


def test_compliance_script_passes_on_clean_repo(tmp_path):
    write_clean_repo(tmp_path)

    result = run_compliance(tmp_path)

    assert result.returncode == 0
    assert "passed" in result.stdout.lower()


def test_compliance_script_fails_on_fake_api_key(tmp_path):
    write_clean_repo(tmp_path)
    (tmp_path / "README.md").write_text(
        "# StoryMirror\nANOTHER_API_KEY=bad\n",
        encoding="utf-8",
    )

    result = run_compliance(tmp_path)

    assert result.returncode != 0
    assert "api key" in result.stdout.lower()
