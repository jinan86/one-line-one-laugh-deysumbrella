#!/usr/bin/env python3
"""One Line, One Laugh — make.fun entry.

Writes a single funny line to /output/entry.txt.
Deterministic: no randomness, no time, no network, no input.
The line is a fixed constant, so every run produces byte-identical output.
"""

import os

ENTRY = "I asked my doctor how much longer I'd live, and he said that depends on the tip."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
