#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (<=199 chars) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten as
funny and as painful as possible.
"""

import os

ENTRY = (
    "Your session expired at 2:47 a.m. on page 4 of 5, after 14 minutes "
    "of staring at it. Your 47-minute form, 3 unsaved drafts and "
    "1,204-word reply are gone. Please log in again to lose them properly."
)

assert "\n" not in ENTRY, "entry must be exactly one line"
assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate is 1-199"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)
    # Read back and re-check the gate on the file actually written, so a
    # bad edit fails loudly here instead of shipping an invalid entry.
    written = open("/output/entry.txt", encoding="utf-8").read()
    assert written == ENTRY + "\n", "written file does not match ENTRY"
    assert 1 <= len(ENTRY) <= 199
    print(ENTRY)


if __name__ == "__main__":
    main()
