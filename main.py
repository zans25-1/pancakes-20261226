#!/usr/bin/env python3
"""One-line recipe for the perfect pancakes.

Writes the single-line entry to /output/entry.txt.
"""
import os

LINE = (
    "Rest lumpy buttermilk batter 10 minutes while coffee brews, fry "
    "in foaming brown butter, flip once when bubbles pop and stay "
    "open: lacy edges, pillow centers, salted maple on top."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 180, "entry must be one short line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
