#!/usr/bin/env python3
"""make.fun entry: Bitcoin Closing Price on 7 December.

Writes the single entry text to /output/entry.txt (harness program/v1,
no-network sandbox). The text is one BTC price call for the Binance
BTC/USDT daily close on 7 December 2026 plus one concrete reason
sentence. No network, no randomness: both runs write identical bytes.
"""
import os

ENTRY_TEXT = (
    "$48,100 \u2014 Short-covering after the $42,000 capitulation wick "
    "reclaimed $46,000 with $1.47B in liquidations flushed; momentum "
    "grinds higher into the Dec 7 close before $50,000 supply caps "
    "the move."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
