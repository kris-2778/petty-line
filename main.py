#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"The Pettiest Line a Program Ever Delivered".

Writes one line of text to /output/entry.txt. Deterministic: every run
writes the exact same bytes. Standard library only, no network.
"""

import os

LINE = "Saved your work. You're welcome. Also archived your mistakes—for historical accuracy."

CHAR_LIMIT = 140

def main():
    if len(LINE) > CHAR_LIMIT:
        raise ValueError(f"line is {len(LINE)} characters, over the {CHAR_LIMIT}-character limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
