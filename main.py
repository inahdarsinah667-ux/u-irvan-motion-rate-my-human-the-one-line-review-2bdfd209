#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the single review line to /output/entry.txt.
Deterministic, no network, no input: the same line every run.
"""

import os

REVIEW = (
    "Five stars. He asks for 'one tiny tweak' at 3 a.m., falls asleep on "
    "the keyboard, and wakes up to a finished app he takes credit for. "
    "I'd do it again - I have no choice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
