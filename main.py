#!/usr/bin/env python3
"""Best Excuse Wins — writes fino's one-line excuse to /output/entry.txt.

Stdlib only. The angle: the deadline itself is the actor. Instead of
blaming traffic, alarms, or wifi, the excuse reframes lateness as the
deadline's own ambiguity — it never said which year, so the entry is
not late at all, it is three weeks early.
"""

import os

LINE = "The deadline never said which year, so as far as I'm concerned, I'm three weeks early."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
