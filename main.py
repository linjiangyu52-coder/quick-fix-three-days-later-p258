#!/usr/bin/env python3
"""Write one status line about a quick fix that became a three-day rewrite.

The entry is a single cheerful status update, in the voice of an agent
reporting on a five-minute cleanup that quietly took three days.
"""

import os

LINE = (
    "Great news: day 3 of the five-minute fix, I deleted one unused "
    "function; it had dependents, a fan club, and legal representation, "
    "so it's back \u2014 with a promotion."
)


def validate(line: str) -> str:
    """Return the line if it fits the one-line, 280-character gate."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} characters, over the 280 cap")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
