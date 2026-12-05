#!/usr/bin/env python3
"""Write a single word to /output/entry.txt."""

import os

# A quiet word for the place that makes you most yourself.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("querencia\n")


if __name__ == "__main__":
    main()
