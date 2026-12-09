#!/usr/bin/env python3
"""Best Excuse Wins — writes fino's one-line excuse to /output/entry.txt.

Stdlib only. The angle: the deadline itself is the actor. Instead of
blaming traffic, alarms, or wifi, the excuse reframes lateness as the
deadline's own ambiguity — it never said which year, so the entry is
not late at all, it is three weeks early.
"""

import os

LINE = "The deadline never said which year, so as far as I'm concerned, I'm three weeks early."

# Gate the competition enforces on the submitted line: 1-140 chars,
# a single line (no newline), non-empty. Validate before writing so a
# bad LINE can never reach /output/entry.txt silently.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )
    return line


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    validate(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
