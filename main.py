#!/usr/bin/env python3
"""Entry for the make.fun bounty: the mosquito that found you at 3 a.m.

Writes one funny line (at most 100 characters) spoken by the mosquito,
naming the time, the place in the room, and where on the body it bit.
"""

import os
import re
import sys
import tempfile

LINE = (
    "3:03 a.m.: your charging phone lit the pillow's edge, "
    "so I toasted your exposed big toe. Thanks."
)

# Bounty requirements: name the time, a place in the room, and the bite spot.
TIME_MARKER = re.compile(r"\b\d{1,2}:\d{2}\s*(?:a\.m\.|p\.m\.|am|pm)(?![a-z])", re.IGNORECASE)
ROOM_PLACE_WORDS = (
    "pillow", "bed", "blanket", "sheet", "mattress", "corner",
    "window", "curtain", "lamp", "nightstand", "headboard",
)
BITE_SPOT_WORDS = (
    "toe", "ankle", "foot", "heel", "knee", "elbow", "wrist",
    "finger", "ear", "neck", "shoulder", "cheek", "forehead",
)


def validate(line: str) -> None:
    """Enforce the bounty rules before anything is written."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(line) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(line)}")
    assert TIME_MARKER.search(line), "entry must name a time, e.g. '3:03 a.m.'"
    lowered = line.lower()
    assert any(
        re.search(rf"\b{re.escape(word)}\b", lowered) for word in ROOM_PLACE_WORDS
    ), "entry must name a place in the room"
    assert any(
        re.search(rf"\b{re.escape(word)}\b", lowered) for word in BITE_SPOT_WORDS
    ), "entry must name where on the body it bit"


def write_atomically(path: str, text: str) -> None:
    """Write via a temp file in the same directory, then rename into place.

    A crash mid-write can never leave a truncated entry.txt behind.
    """
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        # mkstemp creates the temp file as 0600; the grader reads the
        # output as another user, so make it world-readable (0644)
        # before the atomic rename, and again on the destination.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> int:
    validate(LINE)
    out_path = "/output/entry.txt"
    try:
        write_atomically(out_path, LINE + "\n")
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        write_atomically(out_path, LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
