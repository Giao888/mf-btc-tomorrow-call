#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence (gate 1-160 characters) to /output/entry.txt:
an exact BTC/USD closing price for tomorrow plus the one catalyst
that gets it there. The call is bearish and specific rather than
loud: after a steep slide and a failed reclaim of the level where
most holders break even, thin weekend liquidity is exactly when a
fresh low gets printed, because there are too few bids to absorb
one more round of forced selling. No hedging words: one exact
close, one direction, one catalyst, so the call can be checked
against tomorrow's tape and either stands or falls cleanly.
"""

import os

LINE = (
    "BTC closes tomorrow at $45,850: thin Sunday liquidity lets "
    "Friday's $45,620 low break as rate-hike fears keep ETF "
    "buyers sidelined."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-blank line")
    if "$" not in line:
        raise ValueError("entry must name an exact price")
    if "tomorrow" not in line:
        raise ValueError("entry must call tomorrow, not someday")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
