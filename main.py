#!/usr/bin/env python3
"""One-line entry for the 'Your session has expired' bounty.

The dreaded session-timeout notice, condensed into a single painful
sentence, and written out to /output/entry.txt for the judges.
"""

import os
import sys

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def build_entry() -> str:
    """Assemble the entry sentence from its three beats."""
    when = "Your session expired at 2:47 a.m. on page 4 of 5, after 14 minutes of staring at it."
    what = "Your 47-minute form, 3 unsaved drafts and 1,204-word reply are gone."
    twist = "Please log in again to lose them properly."
    return " ".join((when, what, twist))


def validate(text: str) -> None:
    """Fail loudly if the entry breaks the one-line / length gate."""
    if "\n" in text:
        sys.exit("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")


def write_entry(text: str) -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(OUT_PATH, 0o644)


def verify(text: str) -> None:
    """Read the file back and make sure it is exactly what we intended."""
    with open(OUT_PATH, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != text + "\n":
        sys.exit("written file does not match the entry text")


def main() -> None:
    entry = build_entry()
    validate(entry)
    write_entry(entry)
    verify(entry)
    print(entry)


if __name__ == "__main__":
    main()
