#!/usr/bin/env python3
"""The funniest excuse for skipping a meeting.

Writes a single standalone line to /output/entry.txt (1-140 chars).
Deterministic: no input, no network, no randomness.
"""
import os

EXCUSE = "I tried to join from my phone, but my phone joined a different meeting and now I work there."

# Gate from the competition kit: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space, exactly one line.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    """Check the line against the sealed scorer's gate before writing."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError("line must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line)))
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main():
    line = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
