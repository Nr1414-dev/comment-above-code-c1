#!/usr/bin/env python3
"""The Comment Above the Code — one-line comment above fragile production code (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 121 characters, no
trailing newline).
"""

import os

ENTRY = "// Rollback tested: never. Last attempt restored the bug, kept the outage, and deleted the fix. It remains our only plan."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
