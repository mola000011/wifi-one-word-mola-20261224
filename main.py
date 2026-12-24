#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now: a one-word comedy entry.

Writes the single winning line to /output/entry.txt.
"""
from pathlib import Path

ENTRY = "Sloth. My Wi-Fi hangs upside down, thinking about it."
# One word (6 chars) + 8-word note, 53 chars total, no trailing newline.

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
