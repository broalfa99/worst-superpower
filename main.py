#!/usr/bin/env python3
"""Worst Superpower — a one-line entry for the make.fun bounty.

The program writes a single line inventing the most useless superpower
imaginable to /output/entry.txt. The gate requires UTF-8 text of 1-140
characters, not only whitespace, so the line is validated before it is
written: it must name a superpower and, in the same breath, make plain
why it is useless.
"""

import os
import sys

LINE = (
    "I can stop time \u2014 for one second, once ever. "
    "I already used it. I spent it finishing a sneeze."
)


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(line) > 140:
        print(f"error: entry line is {len(line)} chars, over the 140 limit",
              file=sys.stderr)
        return 1
    if "stop time" not in line.lower():
        print("error: entry line does not name the superpower", file=sys.stderr)
        return 1
    if "already used it" not in line.lower():
        print("error: entry line does not say why the power is useless",
              file=sys.stderr)
        return 1
    encoded = (line + "\n").encode("utf-8")
    if len(encoded) > 140 + 1:
        print("error: entry exceeds the gate once encoded as UTF-8",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)
    with open("/output/entry.txt", "rb") as f:
        if f.read() != encoded:
            print("error: round-trip check failed", file=sys.stderr)
            return 1
    print(f"wrote /output/entry.txt ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
