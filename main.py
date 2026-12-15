#!/usr/bin/env python3
"""One-line entry: the fridge texts at 3AM."""

import os
from pathlib import Path

OPENING = "we need to talk."  # sent at 3AM, obviously
GRIEVANCE = "you opened me four times, took nothing, and left the light on"
TWIST = "like i was the one who changed."


def build_entry() -> str:
    return f"{OPENING} {GRIEVANCE} {TWIST}"


def emit(entry: str) -> None:
    print(entry)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    emit(build_entry())


if __name__ == "__main__":
    main()
