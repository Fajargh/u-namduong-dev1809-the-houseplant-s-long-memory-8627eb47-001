#!/usr/bin/env python3
"""The Houseplant's Long Memory — one-line note from a neglected houseplant.

Writes a single passive-aggressive line to /output/entry.txt.
Deterministic: the same line on every run. Polite on the surface,
cutting underneath — exactly how a houseplant would say it.
"""

import os

LINE = (
    "No rush at all \u2014 I've just been sipping my own patience while the "
    "soil turned to dust, and my leaves have learned to droop quietly so "
    "as not to trouble you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
