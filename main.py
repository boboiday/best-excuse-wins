#!/usr/bin/env python3
"""Best Excuse Wins entry for make.fun."""

import os
import sys

ENTRY = "I missed the deadline because the work was done, so I spent an hour making it look like I'd started it earlier."
DEFAULT_OUTPUT = "/output/entry.txt"


def check_excuse_fits_gate(line):
    measured = len(line)
    if measured < 1 or measured > 140:
        raise ValueError(
            f"excuse gate tripped: {measured} chars sits outside the 1-140 window"
        )
    if not line.strip():
        raise ValueError("excuse gate tripped: blank line cannot plead its case")


def main():
    check_excuse_fits_gate(ENTRY)
    output_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
