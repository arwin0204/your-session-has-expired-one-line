#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (<=199 chars) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten
to be as funny and as painful as possible.

Deterministic: no randomness, no clock, no network, no input files.
The entry text is a fixed constant.
"""

import os

ENTRY = (
    "Your session has expired. Please log in again \u2014 "
    "your password is safe, but everything you just typed is already gone."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_ENTRY_CHARS = 199


def main() -> None:
    """Write the fixed entry line, checking the one-line gate first."""
    assert 1 <= len(ENTRY) <= MAX_ENTRY_CHARS, f"entry length {len(ENTRY)} out of gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as out_file:
        out_file.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
