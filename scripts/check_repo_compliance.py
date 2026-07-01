#!/usr/bin/env python3
"""Repository compliance checks for StoryMirror's CPU-first hackathon rules."""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_EXCLUDED_DIRS = {
    ".git",
    ".github",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    ".specify",
    ".venv",
    "dist",
    "node_modules",
    "tests",
    "__pycache__",
}

TEXT_EXTENSIONS = {
    ".css",
    ".env",
    ".example",
    ".html",
    ".ini",
    ".js",
    ".json",
    ".jsx",
    ".md",
    ".py",
    ".toml",
    ".ts",
    ".tsx",
    ".txt",
    ".yml",
    ".yaml",
}

CLOUD_PATTERNS = [
    (
        re.compile(r"\bOPENAI_API_KEY\b", re.IGNORECASE),
        "OpenAI API key reference",
    ),
    (re.compile(r"\bapi\.openai\.com\b", re.IGNORECASE), "OpenAI API endpoint"),
    (re.compile(r"\bopenai\b", re.IGNORECASE), "OpenAI SDK/API reference"),
    (
        re.compile(r"\bGEMINI_API_KEY\b", re.IGNORECASE),
        "Gemini API key reference",
    ),
    (
        re.compile(r"\bgenerativelanguage\.googleapis\.com\b", re.IGNORECASE),
        "Gemini API endpoint",
    ),
    (re.compile(r"\bgoogle-generativeai\b", re.IGNORECASE), "Gemini SDK reference"),
    (
        re.compile(r"\bANTHROPIC_API_KEY\b", re.IGNORECASE),
        "Claude API key reference",
    ),
    (re.compile(r"\banthropic\b", re.IGNORECASE), "Claude SDK/API reference"),
    (re.compile(r"\bapi\.anthropic\.com\b", re.IGNORECASE), "Claude API endpoint"),
    (re.compile(r"\bANOTHER_API_KEY\b", re.IGNORECASE), "placeholder API key"),
]

SECRET_PATTERNS = [
    (
        re.compile(r"\b[A-Z0-9_]*API_KEY\s*=\s*['\"]?[^'\"\s]+", re.IGNORECASE),
        "hardcoded API key assignment",
    ),
    (
        re.compile(r"\b[A-Z0-9_]*SECRET\s*=\s*['\"]?[^'\"\s]+", re.IGNORECASE),
        "hardcoded secret assignment",
    ),
]

README_FORBIDDEN_PATTERNS = [
    (re.compile(r"\bAPI_KEY\b", re.IGNORECASE), "template API_KEY reference"),
    (re.compile(r"\bANOTHER_API_KEY\b", re.IGNORECASE), "template API key"),
    (re.compile(r"\bfake@fake\.com\b", re.IGNORECASE), "fake email address"),
    (re.compile(r"\bMIT license\b", re.IGNORECASE), "incorrect MIT license mention"),
]

GPU_PATTERNS = [
    (re.compile(r"\bcuda\s*[<>=]", re.IGNORECASE), "CUDA dependency pin"),
    (re.compile(r"\bcuda[-_][a-z0-9_.-]+", re.IGNORECASE), "CUDA package/config"),
    (re.compile(r"\bcudnn\b", re.IGNORECASE), "cuDNN reference"),
    (re.compile(r"\btensorRT\b", re.IGNORECASE), "TensorRT reference"),
    (re.compile(r"\bgpu-only\b", re.IGNORECASE), "GPU-only reference"),
    (re.compile(r"\bnvidia-smi\b", re.IGNORECASE), "NVIDIA SMI dependency"),
    (re.compile(r"\btorch\.cuda\b", re.IGNORECASE), "torch.cuda reference"),
    (re.compile(r"\btorch.*\+cu\d+\b", re.IGNORECASE), "CUDA PyTorch dependency"),
]


def iter_repo_files(root: Path):
    checker_path = Path(__file__).resolve()
    for current_root, dir_names, file_names in os.walk(root):
        dir_names[:] = [name for name in dir_names if name not in DEFAULT_EXCLUDED_DIRS]
        current = Path(current_root)

        for file_name in file_names:
            path = current / file_name
            if path.resolve() == checker_path:
                continue
            if path.suffix.lower() in TEXT_EXTENSIONS or file_name in {
                "LICENSE",
                "README",
            }:
                yield path


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="ignore")


def line_number(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def scan_patterns(root: Path, patterns, description: str) -> list[str]:
    findings: list[str] = []
    for path in iter_repo_files(root):
        rel_path = path.relative_to(root)
        text = read_text(path)
        for pattern, label in patterns:
            for match in pattern.finditer(text):
                findings.append(
                    f"{rel_path}:{line_number(text, match.start())}: "
                    f"{description}: {label}"
                )
    return findings


def check_required_files(root: Path) -> list[str]:
    failures: list[str] = []
    required = [
        root / "README.md",
        root / "LICENSE",
        root / "CONTRIBUTING.md",
        root / "CHANGELOG.md",
        root / "USER_MANUAL.md",
        root / "AGENTS.md",
        root / "SECURITY.md",
        root / "CODE_OF_CONDUCT.md",
        root / ".editorconfig",
        root / ".env.example",
        root / "Dockerfile",
        root / ".dockerignore",
        root / ".gitlab-ci.yml",
        root / "requirements.txt",
        root / "cliff.toml",
        root / "docs" / "WORK_DIVISION.md",
        root / "docs" / "SPEC.md",
        root / "docs" / "DEMO_SCRIPT.md",
        root / "docs" / "PHASE_2_CHECKLIST.md",
        root / "docs" / "PHASE_3_AUDIT.md",
        root / "docs" / "PHASE_COMPLETION_CHECKLIST.md",
        root / "docs" / "WEB_DEPLOYMENT.md",
        root / "docs" / "GITLAB_SUBMISSION_STEPS.md",
        root / "docs" / "FINAL_COMPLIANCE_STEPS.md",
        root / "docs" / "ISSUES_PLAN.md",
        root / "docs" / "sample-story.txt",
        root / ".pre-commit-config.yaml",
        root / "frontend" / "package.json",
        root / "specs" / "001-storymirror-mvp" / "spec.md",
        root / "specs" / "001-storymirror-mvp" / "plan.md",
        root / "specs" / "001-storymirror-mvp" / "tasks.md",
    ]

    for path in required:
        if not path.is_file():
            failures.append(f"Missing required file: {path.relative_to(root)}")

    return failures


def check_license(root: Path) -> list[str]:
    license_path = root / "LICENSE"
    if not license_path.is_file():
        return ["LICENSE file is missing"]

    text = read_text(license_path).lower()
    if "gnu affero general public license" not in text and "agpl" not in text:
        return ["LICENSE must mention AGPL / GNU Affero General Public License"]

    return []


def check_readme_positioning(root: Path) -> list[str]:
    readme_path = root / "README.md"
    if not readme_path.is_file():
        return ["README.md is missing"]

    text = read_text(readme_path).lower()
    required_terms = {
        "cpu-first": "README must mention CPU-first",
        "offline-first": "README must mention offline-first",
        "local": "README must mention local execution/inference",
        "ollama": "README must mention Ollama",
        "qwen2.5:1.5b": "README must mention qwen2.5:1.5b",
        "agpl-3.0": "README must mention AGPL-3.0",
    }
    failures = [message for term, message in required_terms.items() if term not in text]
    original_text = read_text(readme_path)
    for pattern, label in README_FORBIDDEN_PATTERNS:
        match = pattern.search(original_text)
        if match:
            failures.append(
                f"README.md:{line_number(original_text, match.start())}: "
                f"forbidden template content: {label}"
            )

    return failures


def check_committed_env_files(root: Path) -> list[str]:
    failures: list[str] = []
    for path in iter_repo_files(root):
        if path.name == ".env.example":
            continue
        if path.name == ".env" or path.name.startswith(".env."):
            failures.append(
                f"Committed environment file is not allowed: {path.relative_to(root)}"
            )
    return failures


def git_tracked_files(root: Path) -> list[Path]:
    try:
        result = subprocess.run(
            ["git", "ls-files"],
            cwd=root,
            capture_output=True,
            text=True,
            check=True,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []

    return [root / line for line in result.stdout.splitlines() if line]


def check_committed_database_files(root: Path) -> list[str]:
    failures: list[str] = []
    for path in git_tracked_files(root):
        if path.suffix.lower() in {".db", ".sqlite", ".sqlite3"}:
            failures.append(
                f"Committed database file is not allowed: {path.relative_to(root)}"
            )
    return failures


def check_ci_pipeline(root: Path) -> list[str]:
    ci_path = root / ".gitlab-ci.yml"
    if not ci_path.is_file():
        return [".gitlab-ci.yml is missing"]

    text = read_text(ci_path).lower()
    required_terms = [
        "format",
        "lint",
        "type_check",
        "test",
        "coverage",
        "deploy",
        "check_repo_compliance.py",
        "npm ci",
        "npm run lint",
        "npm run build",
        "vite_base_path=",
        "ruff check",
        "black --check",
        "pytest",
        "bandit",
        "pip-audit",
        "npm audit",
        "pre-commit run --all-files",
        "mypy backend",
        "pytest --cov=backend",
        "detect-secrets",
        "git-cliff --config cliff.toml",
        "pages:",
        "artifacts:",
        "environment:",
        "production",
    ]
    failures = [
        f".gitlab-ci.yml is missing required command or job content: {term}"
        for term in required_terms
        if term not in text
    ]
    if "when: manual" in text:
        failures.append(".gitlab-ci.yml must not define manual-only validation jobs")
    if 'echo "pass"' in text or "echo 'pass'" in text or "exit 0" in text:
        failures.append(".gitlab-ci.yml must not use echo/pass stub commands")
    if "vite_base_path=" in text and (
        "ci_project_name" not in text and "/storymirror/" not in text
    ):
        failures.append(
            ".gitlab-ci.yml Pages build must set VITE_BASE_PATH to the project path"
        )
    return failures


def check_pre_commit_config(root: Path) -> list[str]:
    config_path = root / ".pre-commit-config.yaml"
    if not config_path.is_file():
        return [".pre-commit-config.yaml is missing"]

    text = read_text(config_path).lower()
    failures: list[str] = []
    if "mypy" not in text:
        failures.append(".pre-commit-config.yaml must include a mypy hook")
    if "detect-secrets" not in text and "gitleaks" not in text:
        failures.append(
            ".pre-commit-config.yaml must include detect-secrets or gitleaks"
        )
    if "bandit" not in text:
        failures.append(".pre-commit-config.yaml must include a bandit hook")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        default=Path(__file__).resolve().parents[1],
        type=Path,
        help="Repository root to scan",
    )
    args = parser.parse_args()
    root = args.root.resolve()

    failures: list[str] = []
    failures.extend(check_required_files(root))
    failures.extend(check_license(root))
    failures.extend(check_readme_positioning(root))
    failures.extend(check_committed_env_files(root))
    failures.extend(check_committed_database_files(root))
    failures.extend(check_ci_pipeline(root))
    failures.extend(check_pre_commit_config(root))
    failures.extend(
        scan_patterns(root, CLOUD_PATTERNS, "cloud API usage is disallowed")
    )
    failures.extend(
        scan_patterns(root, SECRET_PATTERNS, "secrets must not be committed")
    )
    failures.extend(
        scan_patterns(root, GPU_PATTERNS, "GPU/CUDA-only usage is disallowed")
    )

    if failures:
        print("StoryMirror repository compliance check failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("StoryMirror repository compliance check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
