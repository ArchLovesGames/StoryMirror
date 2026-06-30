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
    (root / ".gitlab-ci.yml").write_text(
        "\n".join(
            [
                "stages: [validate, frontend, backend, security, compliance]",
                "repo_compliance:",
                "  script:",
                "    - python3 scripts/check_repo_compliance.py",
                "markdown_audit:",
                "  script:",
                "    - python3 scripts/check_markdown.py",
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
                "    - black --fast --check backend tests scripts",
                "backend_tests:",
                "  script:",
                "    - pytest tests",
                "backend_schema_test:",
                "  script:",
                "    - pytest tests/test_analyze_schema.py",
                "backend_security:",
                "  script:",
                "    - bandit -r backend",
                "backend_dependency_audit:",
                "  script:",
                "    - pip-audit -r requirements.txt",
                "pre_commit:",
                "  script:",
                "    - pre-commit run --all-files",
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
    (root / "docs" / "ISSUES_PLAN.md").write_text(
        "# Phase 3 Issues Plan\n", encoding="utf-8"
    )
    (root / "docs" / "sample-story.txt").write_text(
        "The rain sounded like old memories returning.\n", encoding="utf-8"
    )
    (root / ".pre-commit-config.yaml").write_text(
        "repos: []\n",
        encoding="utf-8",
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
