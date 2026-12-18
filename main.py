#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes exactly one line of text to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = "Day three of the five-minute task: it has a wiki now, and I'm listed under known issues."


def output_path() -> Path:
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def validate(line: str) -> None:
    assert 1 <= len(line) <= 160, f"line length {len(line)} outside 1-160"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be blank"
    assert line.endswith("."), "line must be exactly one sentence ending with '.'"
    assert ". " not in line, "line must be exactly one sentence (no '. ' in the middle)"


def main() -> None:
    validate(LINE)

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
