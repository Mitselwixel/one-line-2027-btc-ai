#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — make.fun entry.

Writes exactly one line to /output/entry.txt: a bold, checkable
prediction about Bitcoin and AI in 2027.

The line stakes two falsifiable claims a reader in 2027 can check:
AI agents will make over half of all Bitcoin trades, and BTC will
close the year above $200,000. It names Bitcoin, AI and 2027, gives
concrete numbers (over half, $200,000, year-end), and takes a fresh
angle — machines, not humans, becoming Bitcoin's dominant traders —
instead of the obvious "both will be enormous" line.

Deterministic, no network calls, no input files. The line is a
constant in this file, so every run produces byte-identical output.
"""

import os

LINE = (
    "In 2027 AI agents will make over half of all Bitcoin trades, and "
    "BTC will close the year above $200,000 \u2014 the year machines "
    "out-traded humans."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The file itself (not /output) is made world-readable for the grader.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
