#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review (make.fun).

Writes one short Yelp review, written by a dog about the vacuum
cleaner, to /output/entry.txt. Pure standard library, deterministic:
every run writes the same bytes.
"""

import os
import re

REVIEW = (
    "The vacuum: 1 star. It roars, steals the crumbs I was saving, "
    "and never once offered a belly rub. "
    "I barked for an hour. It left. I won."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(review):
    """Check the review against the competition gate.

    Returns the review's character and word counts, computed once
    here so main() does not re-measure the same text.
    """
    char_count = len(review)
    if not review or not review.strip():
        raise ValueError("review must not be empty or only whitespace")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if char_count > MAX_CHARS:
        raise ValueError(
            "review is %d chars, over the %d-char limit" % (char_count, MAX_CHARS)
        )
    if not re.search(r"\b\d+ stars?\b", review):
        raise ValueError("review must contain a star rating (e.g. '1 star')")
    return char_count, len(review.split())


def main():
    char_count, word_count = validate(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)
    print("chars: %d" % char_count)
    print("words: %d" % word_count)
    print("wrote: %s" % OUTPUT_PATH)


if __name__ == "__main__":
    main()
