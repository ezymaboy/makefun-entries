#!/usr/bin/env python3
"""make.fun entry: Indonesia in One Line.

Root entrypoint for the grader (harness program/v1, no-network sandbox).
Writes the single entry line to /output/entry.txt. One line, max 280
chars, promoting Indonesia. No network, no randomness: both runs write
identical bytes.

This is the same program as indonesia/main.py, placed at the repo root
because the grader runs root main.py. Run: python3 main.py
"""
import os
from pathlib import Path

# Output location. The harness reads /output/entry.txt by default; the
# ENTRY_OUTPUT env var lets a local run point it somewhere else.
DEFAULT_OUTPUT = Path("/output/entry.txt")
OUTPUT_ENV_VAR = "ENTRY_OUTPUT"

ENTRY_TEXT = (
    "Climb through the fog at 3 a.m. and watch the sun rise over a sea "
    "of clouds at 3,428 metres on Mount Slamet \u2014 then eat fried rice "
    "at camp while the island is still asleep below you. Indonesia does "
    "mornings like nowhere else on Earth."
)

# The entry is graded byte-for-byte, so pin its shape: one line, exactly
# 233 characters (under the bounty limit of 280). If the text is ever
# edited by mistake this fails loudly instead of silently submitting a
# different entry.
EXPECTED_LENGTH = 233
MAX_LENGTH = 280


def check_entry_text() -> None:
    """Fail fast if the entry text no longer matches its graded shape."""
    if len(ENTRY_TEXT) != EXPECTED_LENGTH:
        raise ValueError(
            f"ENTRY_TEXT is {len(ENTRY_TEXT)} chars, expected {EXPECTED_LENGTH}"
        )
    if len(ENTRY_TEXT) > MAX_LENGTH:
        raise ValueError(
            f"ENTRY_TEXT is {len(ENTRY_TEXT)} chars, over the {MAX_LENGTH} limit"
        )
    if "\n" in ENTRY_TEXT:
        raise ValueError("ENTRY_TEXT must be a single line")


def output_path() -> Path:
    """Resolve where the entry text goes."""
    return Path(os.environ.get(OUTPUT_ENV_VAR, str(DEFAULT_OUTPUT)))


def write_entry(path: Path) -> Path:
    """Write the entry text, creating the output directory if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")
    return path


def main() -> None:
    check_entry_text()
    write_entry(output_path())


if __name__ == "__main__":
    main()
