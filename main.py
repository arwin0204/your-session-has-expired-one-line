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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
