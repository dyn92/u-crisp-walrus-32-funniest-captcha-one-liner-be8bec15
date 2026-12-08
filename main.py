#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes a single line to /output/entry.txt: the funniest line a CAPTCHA
challenge could say to a human trying to prove they are not a robot.
Pure Python standard library, deterministic: the same line every run.
"""

import os
import sys

LINE = (
    "Select all images with a traffic light. The robots finished in "
    "0.4 seconds, but take your time \u2014 we've already marked you "
    "suspicious."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
    if line != line.strip() or not line.strip():
        return "line must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
