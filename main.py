#!/usr/bin/env python3
"""Wallet Yelp Review entry: write the one-line review to /output/entry.txt."""
import os

ENTRY = (
    "Two stars, with love: Dan pays $14.99 a month for a meditation app he "
    "opens only to check it renewed, then calms down with a $6.50 oat "
    "latte. I fund both, breathe neither."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back guard: the gate takes 1-199 UTF-8 chars, not whitespace only.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY and 1 <= len(written) <= 199 and written.strip()


if __name__ == "__main__":
    main()
