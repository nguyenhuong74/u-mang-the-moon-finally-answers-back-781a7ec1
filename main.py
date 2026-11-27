#!/usr/bin/env python3
"""make.fun entry for "The Moon Finally Answers Back".

Writes one line of text, in the voice of the Moon answering at last
the wishes, howls and late-night promises of everyone staring up at
it, to /output/entry.txt.

Stdlib only, no network, no randomness, reads nothing outside this
repository: every run produces byte-identical output.
"""

import os

LINE = (
    "Four billion years of wishes, howls, and 2 a.m. promises \u2014 "
    "and not one of you has ever asked how I'm doing."
)


def main() -> None:
    # The gate requires 1-240 characters of non-whitespace UTF-8 text.
    if not 1 <= len(LINE) <= 240:
        raise ValueError(f"line must be 1-240 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("the entry must be a single line of text")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
