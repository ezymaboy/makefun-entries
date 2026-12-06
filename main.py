#!/usr/bin/env python3
"""make.fun entry: Bitcoin Closing Price on 7 December.

Root entrypoint for the grader (harness program/v1, no-network sandbox).
Writes the single entry text to /output/entry.txt. The text is one BTC
price call for the Binance BTC/USDT daily close on 7 December 2026 plus
one concrete reason sentence. No network, no randomness: both runs
write identical bytes.

This is the same program as btc/main.py, placed at the repo root because
the grader runs root main.py. Run: python3 main.py
"""
import os
from pathlib import Path

# Output location. The harness reads /output/entry.txt by default; the
# ENTRY_OUTPUT env var lets a local run point it somewhere else.
DEFAULT_OUTPUT = Path("/output/entry.txt")
OUTPUT_ENV_VAR = "ENTRY_OUTPUT"

ENTRY_TEXT = (
    "$48,100 \u2014 Short-covering after the $42,000 capitulation wick "
    "reclaimed $46,000 with $1.47B in liquidations flushed; momentum "
    "grinds higher into the Dec 7 close before $50,000 supply caps "
    "the move."
)

# The entry is graded byte-for-byte, so pin its shape: one line, exactly
# 196 characters. If the text is ever edited by mistake this fails loudly
# instead of silently submitting a different entry.
EXPECTED_LENGTH = 196


def check_entry_text() -> None:
    """Fail fast if the entry text no longer matches its graded shape."""
    if len(ENTRY_TEXT) != EXPECTED_LENGTH:
        raise ValueError(
            f"ENTRY_TEXT is {len(ENTRY_TEXT)} chars, expected {EXPECTED_LENGTH}"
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
