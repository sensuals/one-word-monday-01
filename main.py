#!/usr/bin/env python3
"""One Word Monday — entry for make.fun contest u-aldy998-one-word-monday-5ee29a92.

Writes exactly the word "Inboxambush" (11 characters, no trailing newline)
to /output/entry.txt. Monday in one word: the weekend inbox lying in wait.
"""

import os

WORD = "Inboxambush"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(word: str = WORD) -> None:
    """Write the single-word entry, refusing anything the gate would reject."""
    if not word or word.strip() != word or len(word) > 16:
        raise ValueError("entry must be one word of 1-16 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
