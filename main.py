#!/usr/bin/env python3
"""Your Fridge's Worst Advice — writes one line of terrible advice from a
toaster to its owner to /output/entry.txt.

The line is 141 characters, one line, no trailing newline. The gate
requires UTF-8 text of 1-280 characters, so the program validates the
length and the single-line shape before writing.
"""

import os

ENTRY = "I only browned one side of your toast because the other side asked for privacy - that's 50% done in 4 minutes, and in this house 50% is an A."

OUTPUT_PATH = "/output/entry.txt"

# Sealed gate for this competition: UTF-8 text of 1-280 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


def validate_entry(text):
    """Check the line against the competition gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (GATE_MIN_CHARS, GATE_MAX_CHARS, len(text))
        )
    if text.strip() != text or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write one validated line to the gate's output path."""
    line = validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return line


def verify_output(expected, path=OUTPUT_PATH):
    """Read the written file back and confirm it is byte-identical."""
    with open(path, "rb") as f:
        data = f.read()
    if data.decode("utf-8") != expected:
        raise ValueError("written entry differs from the chosen line")
    return len(data)


def main():
    line = write_entry(ENTRY)
    verify_output(line)


if __name__ == "__main__":
    main()
