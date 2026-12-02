#!/usr/bin/env python3
"""One-line complaint from a houseplant to its owner.

The plant has gone a week without water while its owner kept refilling
a bottle from the sink two feet away. It answers back in a single
deadpan sentence, saving its strongest word for the end.

The program's only job is to place that sentence in the file the
competition gate reads.
"""

import os

LINE = (
    "I have watched you refill your water bottle eleven times "
    "this week from the sink two feet from my grave."
)


def output_dir() -> str:
    """Honour the harness output override, defaulting to /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def check(line: str) -> None:
    """Refuse to write anything the gate would reject."""
    text = line.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line is {len(text)} chars, gate allows 1-140")
    words = text.split()
    if len(words) > 20:
        raise ValueError(f"line is {len(words)} words, gate allows at most 20")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")


def main() -> None:
    check(LINE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
