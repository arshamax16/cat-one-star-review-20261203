#!/usr/bin/env python3
"""One-star review of the owner's work-from-home setup, written by the cat."""

import os

OUTPUT_PATH = "/output/entry.txt"

REVIEW = (
    "One star. He bought a chair and still sits on me. "
    "Keyboard warm, meetings endless, lap time now a calendar invite. "
    "I live here."
)


def main():
    if not 1 <= len(REVIEW) <= 130:
        raise ValueError("review must be 1-130 characters")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
