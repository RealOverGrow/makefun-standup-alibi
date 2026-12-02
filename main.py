#!/usr/bin/env python3
"""Standup Alibi Sprint — writes the funniest excuse for missing
morning standup to /output/entry.txt. One sentence, no more."""

import os

ALIBI = (
    "My smart alarm and my bed held a secret meeting, voted "
    "unanimously that I needed more sleep, and I was outvoted "
    "two to one."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALIBI + "\n")
    print(ALIBI)


if __name__ == "__main__":
    main()
