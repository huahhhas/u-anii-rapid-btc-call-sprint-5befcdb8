#!/usr/bin/env python3
"""Rapid BTC Call Sprint — write one committed Bitcoin price call.

Writes a single line (one sentence, 151 characters) to entry.txt in the
output directory. Standard library only, no network access at run time,
deterministic output.

Usage:
    python3 main.py [OUTPUT_DIR]

With no argument, the output directory comes from the MAKEFUN_OUTPUT_DIR
environment variable (set by the grader), defaulting to the current
directory.
"""

import os
import sys

ENTRY = (
    "Bitcoin bounces off the $44,000 holder-cost floor toward $48,000 this "
    "week, as the quantum-scare flush that wiped billions in leveraged "
    "longs runs dry."
)


def main(argv):
    # Self-check gate: validate the entry line before writing it.
    if not ENTRY or not ENTRY.strip():
        print("error: entry line is blank", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 160:
        print(
            f"error: entry line must be 1-160 characters, got {len(ENTRY)}",
            file=sys.stderr,
        )
        return 1
    if len(argv) > 1:
        out_dir = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
