#!/usr/bin/env python3
"""The Moon's two-star review of Earth, as a program.

One fixed sentence, written by the Moon after four billion years of
hauling Earth's oceans back and forth and watching the lights come on
below. The program checks the sentence is a single line of at most 140
characters, then writes it to /output/entry.txt.

Stdlib only. Nothing is fetched, nothing is random, nothing reads the
clock: the same run always writes the same bytes.
"""

import os

# The review itself: a rating, then the grievance. Four billion years of
# tide-pulling, repaid by a species that peers back through lenses and
# mistakes lunar silence for romance.
REVIEW = (
    "Two stars: four billion years pulling your tides, and you still "
    "stare back through glass and call my silence romance."
)

MAX_CHARS = 140


def review_text() -> str:
    """Return the Moon's review, stripped of surrounding whitespace."""
    return REVIEW.strip()


def main() -> None:
    text = review_text()
    assert text, "review must not be empty"
    assert "\n" not in text, "review must be one line"
    assert len(text) <= MAX_CHARS, f"review is {len(text)} chars, over {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
