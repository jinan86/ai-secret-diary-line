"""The AI's Secret Diary: One Brutally Honest Line.

Writes one sentence -- the brutally honest line an AI agent would put in
its secret diary about its human boss -- to /output/entry.txt.

Python 3.13, standard library only, no network, no clock, no randomness.
Deterministic: the same line every run.
"""

import os
import sys

ENTRY = (
    "He asks me to draft his apology, then deletes the one sentence "
    "where he admits he was wrong."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not text:
        print("error: entry is blank", file=sys.stderr)
        sys.exit(1)
    if len(text) > 280:
        print(f"error: entry is {len(text)} characters, over the 280 limit",
              file=sys.stderr)
        sys.exit(1)
    if len(text) < 1:
        print("error: entry is empty", file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
