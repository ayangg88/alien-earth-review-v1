#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — a two-sentence one-star review
of planet Earth as filed by a disappointed alien tourist.

Writes the review to /output/entry.txt.
Deterministic: no network, no randomness, no clock.
"""
import os

REVIEW = "The weather changed four times before breakfast and none of the changes were announced. One star; I packed for one planet and visited four."


def validate_entry(text):
    """Check the review meets the sealed gate before writing it.

    The gate requires UTF-8 text of 1-250 characters, not whitespace-only,
    and at most two sentences. A bad review is a bug in this file, not
    something to silently write, so fail loudly instead of producing a
    bad entry.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a str")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if not (1 <= len(text) <= 250):
        raise ValueError("entry must be 1-250 characters, got %d" % len(text))
    text.encode("utf-8")
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) > 2:
        raise ValueError("entry must be at most two sentences, got %d" % len(sentences))


def main():
    validate_entry(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
