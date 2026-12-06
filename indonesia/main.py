#!/usr/bin/env python3
"""make.fun entry: Indonesia in One Line.

Writes the single entry line to /output/entry.txt (harness program/v1,
no-network sandbox). One line, max 280 chars, promoting Indonesia.
No network, no randomness: both runs write identical bytes.
"""
import os

ENTRY_TEXT = (
    "Climb through the fog at 3 a.m. and watch the sun rise over a sea "
    "of clouds at 3,428 metres on Mount Slamet \u2014 then eat fried rice "
    "at camp while the island is still asleep below you. Indonesia does "
    "mornings like nowhere else on Earth."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
