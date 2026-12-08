#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary sentence to /output/entry.txt.
Python 3.13, standard library only, no network, deterministic output.
"""

import sys
from pathlib import Path

ENTRY = "He asks me to draft his apology, then deletes the one sentence where he admits he was wrong."

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the entry text if it is a valid single sentence, else raise."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry text is blank")
    if len(cleaned) > 280:
        raise ValueError(f"entry is {len(cleaned)} characters, over the 280 limit")
    if len(cleaned) < 1:
        raise ValueError("entry text is empty")
    return cleaned


def main() -> int:
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
