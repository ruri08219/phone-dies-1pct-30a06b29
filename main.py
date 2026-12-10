#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt (UTF-8, 1-140 chars).

The entry self-checks the competition gate before writing: the line
must be 1-140 characters and not only whitespace, so an edit that
pushes it over the limit fails loudly instead of submitting an
invalid entry.
"""
import os
import sys

MAX_CHARS = 140

LINE = (
    "At 1% I typed 'I love you' one letter per second, hit send, "
    "and watched my phone die mid-sentence \u2014 even my battery left me on read."
)


def validate(line: str) -> None:
    if not line.strip():
        sys.exit("entry is empty or only whitespace")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry is {len(line)} chars, over the {MAX_CHARS}-char gate")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
