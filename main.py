#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 — make.fun entry."""

import os
from pathlib import Path

LINE = "★★☆☆☆ — A daring solo performance: he set 47 alarms, slept through all of them, then announced the sequel, 'Starting Monday,' to an empty room."


def validate(line: str) -> str:
    if not line or not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if len(line) > 200:
        raise ValueError(f"line is {len(line)} characters; limit is 200")
    stripped = line.strip()
    if len(stripped) >= 2 and stripped[0] == stripped[-1] and stripped[0] in ("'", '"'):
        raise ValueError("line must not be wrapped in quotes")
    return line


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
