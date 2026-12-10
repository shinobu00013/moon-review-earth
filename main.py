#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
four billion years of watching it, to /output/entry.txt.

Stdlib only. Deterministic: no network, no randomness, no clock.
The line is fixed text, chosen once and written verbatim.
"""

import os

LINE = (
    "Two stars: four billion years pulling your tides, and you still "
    "stare back through glass and call my silence romance."
)

MAX_CHARS = 140


def main() -> None:
    text = LINE.strip()
    assert text, "entry line must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
