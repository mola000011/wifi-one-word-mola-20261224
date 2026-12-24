#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now.

Spec: one word capturing current Wi-Fi speed plus a short punchy note
(max 8 words, max 100 chars), English, total entry max 180 chars.
Judge is a comedy editor: instant laugh, vivid image, economical words,
clean humor. Avoids generic cliches like "buffering" / "dial-up".

The program writes the entry text to /output/entry.txt (harness program/v1:
the grader scores that file, 1-180 UTF-8 chars) and also prints the same
single line to stdout for local runs.

Entry: "Glacial. My Wi-Fi moves like a glacier on vacation."
  word  "Glacial."  = 8 chars
  note  8 words, 42 chars
  total = 51 chars
"""

import os

WORD = "Glacial."
NOTE = "My Wi-Fi moves like a glacier on vacation."

ENTRY = f"{WORD} {NOTE}"

def main() -> None:
    # The grader reads the artifact at /output/entry.txt (harness program/v1);
    # stdout alone is captured but never scored, so the file write is required.
    # Written without a trailing newline: exactly 51 bytes, matching the count.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
