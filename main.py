#!/usr/bin/env python3
"""One Word Monday — entry for make.fun contest u-aldy998-one-word-monday-5ee29a92.

Writes exactly the word "Groanday" (8 characters, no trailing newline)
to /output/entry.txt.
"""

import os

WORD = "Groanday"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
