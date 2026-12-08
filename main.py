#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes a single line to /output/entry.txt: the funniest line a CAPTCHA
challenge could say to a human trying to prove they are not a robot.
Pure Python standard library, deterministic: the same line every run.
"""

import os

LINE = (
    "Select all images with a traffic light. The robots finished in "
    "0.4 seconds, but take your time \u2014 we've already marked you "
    "suspicious."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
