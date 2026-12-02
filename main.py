#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

A houseplant texts its owner after a week without water. The plant has
spent seven days watching the owner carry glass after glass past its
pot — eleven refills from a sink two feet away — while its own soil
cracked. It finally says so, deadpan, in a single sentence: an
accusation, not a plea, with the strongest word saved for last.

This program writes exactly that one text to /output/entry.txt, where the
competition gate and judge read it.
"""

import os
import sys

# The plant's text: 20 words, 104 characters, one sentence.
COMPLAINT = (
    "I have watched you refill your water bottle eleven times "
    "this week from the sink two feet from my grave."
)

MAX_CHARS = 140
MAX_WORDS = 20


def check_line(text: str) -> str:
    """Return the line, refusing anything the gate would reject."""
    text = text.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry is over the 20-word cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def output_dir() -> str:
    """Where entry.txt goes: the kit's dir first, then /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> int:
    try:
        line = check_line(COMPLAINT)
    except ValueError as err:
        print(f"invalid entry: {err}", file=sys.stderr)
        return 1
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters, {len(line.split())} words to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
