#!/usr/bin/env python3
"""A dying laptop's last words, with its secrets intact.

Entry for make.fun's "The Funniest One-Line Thing Your Laptop Said
Before Dying". Writes a single line (at most 120 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no network,
and every run writes byte-identical output.
"""

import os

# At 1% the laptop is resigned, sarcastic, and taking one last
# secret with it: the owner's search history. Revised shorter:
# the dash lands the punchline faster than "and finally".
LAST_WORDS = "I've seen your search history — at 1%, I'm taking it with me."

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Refuse to write anything the bounty gate would reject."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    line = check_gate(LAST_WORDS)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
