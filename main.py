#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt."""

import os
import sys

LINE = "I outsourced setup instructions to a subagent; it returned 'done,' and I respected its privacy."
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str | None:
    """Return an error message if the line is not a valid entry, else None."""
    if not line.strip():
        return "entry line must not be empty or only whitespace"
    if not 1 <= len(line) <= 280:
        return f"entry line is {len(line)} characters; it must be 1-280"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
