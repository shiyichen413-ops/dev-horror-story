#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes a single one-sentence developer horror story (1-200 characters,
UTF-8) to /output/entry.txt. Deterministic: the same text every run.
"""

import os

ENTRY = (
    "For two years the backup job reported 'success' every night \u2014 then "
    "the disks died, someone opened the backup folder, and found it empty."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
