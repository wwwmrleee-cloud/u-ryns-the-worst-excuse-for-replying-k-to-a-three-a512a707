#!/usr/bin/env python3
"""The Worst Excuse for Replying 'k' to a Three-Paragraph Message.

Writes one funny one-line excuse (125 characters) to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence.
"""

import os

ENTRY = (
    "I read your three paragraphs 4 times, wrote 6 drafts, "
    "and sent 'k' because draft 7 was just the word 'same' "
    "in a trench coat."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(text: str) -> None:
    """Gate the entry before writing: single clean line, 1-280 chars."""
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "\t" not in text, "entry must not contain tabs"
    assert all(ord(c) >= 0x20 for c in text), "entry must not contain control characters"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.isascii(), "entry must be plain ASCII"


def main() -> None:
    validate(ENTRY)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify byte-for-byte: what we wrote is what the judge gets.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    validate(written)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
