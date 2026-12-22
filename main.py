#!/usr/bin/env python3
"""Entry for the make.fun bounty: the mosquito that found you at 3 a.m.

Writes one funny line (at most 100 characters) spoken by the mosquito,
naming the time, the place in the room, and where on the body it bit.
"""

import os
import sys

LINE = (
    "3:03 a.m.: your charging phone lit the pillow's edge, "
    "so I toasted your exposed big toe. Thanks."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(line)}")


def main() -> int:
    validate(LINE)
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
