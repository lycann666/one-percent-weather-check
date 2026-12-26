#!/usr/bin/env python3
"""Write one dramatic, funny final line from a phone at 1 percent battery."""

import os
from pathlib import Path

ENTRY = (
    "Plug me in, I'm at 1%\u2014no, sure, first check the weather "
    "in a city you'll never visit."
)


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 159:
        raise ValueError("entry must be between 1 and 159 characters")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
