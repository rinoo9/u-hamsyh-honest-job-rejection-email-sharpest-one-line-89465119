#!/usr/bin/env python3
"""Honest Job Rejection Email - Sharpest One-Line Translation Wins.

Writes one sentence to /output/entry.txt: the brutally honest translation
of "We decided to move forward with other candidates".
Deterministic: every run writes the exact same bytes.
"""

import os

ENTRY = "We hired the hiring manager's nephew, and your application only ever existed to make the process look fair."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
