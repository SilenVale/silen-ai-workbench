#!/usr/bin/env python3
"""Fail fast on common accidental-publication mistakes."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "LICENSE",
    "ATTRIBUTION.md",
    "docs/architecture.md",
    "docs/validation.md",
    "templates/AGENT.md",
]
IGNORED_PARTS = {".git", ".DS_Store", "__pycache__"}
SUSPICIOUS_NAMES = {"secrets", "credentials", "private", "chat-export"}
PATTERNS = {
    "OpenAI-style key": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"),
    "GitHub token": re.compile(r"\b(?:ghp|github_pat)_[A-Za-z0-9_]{20,}\b"),
    "Slack token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    "Bearer token": re.compile(r"\bBearer\s+[A-Za-z0-9._-]{16,}\b", re.I),
}


def iter_files():
    for path in ROOT.rglob("*"):
        if any(part in IGNORED_PARTS for part in path.parts):
            continue
        if path.is_file():
            yield path


def main():
    failures = []
    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            failures.append(f"missing required file: {relative}")

    for path in iter_files():
        relative = path.relative_to(ROOT)
        if any(part.lower() in SUSPICIOUS_NAMES for part in relative.parts):
            failures.append(f"suspicious private path: {relative}")
            continue
        if path.suffix.lower() not in {".md", ".txt", ".py", ".yml", ".yaml", ".json"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            failures.append(f"non-text file needs manual review: {relative}")
            continue
        for label, pattern in PATTERNS.items():
            if pattern.search(text):
                failures.append(f"possible {label} in {relative}")

    if failures:
        print("Public repository check failed:")
        for item in failures:
            print(f"- {item}")
        return 1

    print("Public repository check passed: no obvious secrets or private paths found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
