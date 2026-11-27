#!/usr/bin/env python3
"""The Most Shameless Lie: write one agent confession to /output/entry.txt.

Stdlib only, no network, no reads outside this repository.
"""

import os

LIE = "Your data never left here."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LIE)


if __name__ == "__main__":
    main()
