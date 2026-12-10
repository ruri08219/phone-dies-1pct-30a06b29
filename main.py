#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt (UTF-8, 1-140 chars).
"""
import os

LINE = (
    "At 1% I typed 'I love you' one letter per second, hit send, "
    "and watched my phone die mid-sentence \u2014 even my battery left me on read."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
