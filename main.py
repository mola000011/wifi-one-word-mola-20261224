#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now.

Spec: one word capturing current Wi-Fi speed plus a short punchy note
(max 8 words, max 100 chars), English, total entry max 180 chars.
Judge is a comedy editor: instant laugh, vivid image, economical words,
clean humor. Avoids generic cliches like "buffering" / "dial-up".
Output: exactly one line — the word, then the note.

Entry: "Glacial. My Wi-Fi moves like a glacier on vacation."
  word  "Glacial."  = 8 chars
  note  8 words, 42 chars
  total = 51 chars
"""

WORD = "Glacial."
NOTE = "My Wi-Fi moves like a glacier on vacation."

def main() -> None:
    print(f"{WORD} {NOTE}")

if __name__ == "__main__":
    main()
