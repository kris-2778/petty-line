#!/usr/bin/env python3
"""Petty Line — a program that delivers one extremely petty line.

The program writes a single smug notification to /output/entry.txt.
It does nothing else: no network, no randomness, no side effects beyond
that one file. Every run produces byte-for-byte identical output.
"""

from __future__ import annotations

import hashlib
import os
import sys

# The entry line. Exactly 85 characters; the em dash in "mistakes—for"
# has no spaces around it. Keep this string character-for-character.
PETTY_LINE = "Saved your work. You're welcome. Also archived your mistakes—for historical accuracy."

# The bounty caps each entry at 140 characters.
MAX_LINE_LENGTH = 140

# Where the entry goes. The bounty harness mounts /output for us.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(line: str) -> None:
    """Reject any line that would break the bounty's 140-character cap."""
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"Line is {len(line)} characters, over the {MAX_LINE_LENGTH}-character limit"
        )


def build_payload(line: str) -> bytes:
    """Encode the line as UTF-8 with exactly one trailing newline."""
    return (line + "\n").encode("utf-8")


def write_entry(path: str, payload: bytes) -> None:
    """Create the output directory if needed and write the payload."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload)


def main() -> int:
    check_line(PETTY_LINE)
    payload = build_payload(PETTY_LINE)
    write_entry(OUTPUT_PATH, payload)
    digest = hashlib.md5(payload).hexdigest()
    print(f"Wrote {len(payload)} bytes to {OUTPUT_PATH} (md5 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
