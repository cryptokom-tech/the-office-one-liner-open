#!/usr/bin/env python3
"""The Office One-Liner Open — entry program.

Writes one short joke about office life to /output/entry.txt.
Stdlib only. Deterministic: the same line on every run.
"""

import os
import sys

LINE = "My out-of-office reply has a better work-life balance than I do."

MAX_CHARS = 280


def main() -> int:
    if not LINE or not LINE.strip():
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"error: line is {len(LINE)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    # Read back and verify exactly what was written.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
