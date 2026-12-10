"""The Moon files a one-line review of Earth.

A tiny program that speaks for the Moon: one star, one line,
filed straight from the night shift. Standard library only,
deterministic, no network, no surprises.
"""

import os

REVIEW = (
    "One star. Earth never turns its lights off, never says thanks, "
    "and still expects me to pull the night shift for free."
)


def compose_review():
    """Return the Moon's review as exactly one line."""
    line = REVIEW.strip()
    if "\n" in line:
        raise ValueError("review must stay a single line")
    return line


def deliver(text):
    """Print the review, and file the same line under /output."""
    print(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def main():
    deliver(compose_review())


if __name__ == "__main__":
    main()
