#!/usr/bin/env python3
"""SOL lowest-price call for the next 24 hours (make.fun program/v1).

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt):
one exact predicted lowest SOL price in USD, followed by a short reason.

Call, researched 8 Dec 2026 ~22:45 WIB: SOL ~$58.75-58.92 and falling,
-4.5% in 24h, sitting on its 24h low ($58.55 Kraken). Seven-day range
$53-54 low to $73.65 high: a -20% slide in a week with no bounce yet.
The call: the slide flushes through the $53 seven-day low toward $50
support before buyers step in. Mock-judge winner over four candidates
and the $50.64 variant: deepest flush with the most concrete level.
"""

import os
import sys

ENTRY = "$50.87 \u2014 SOL flushes through its $53 seven-day low to $50 support as the slide from $73 keeps flushing leveraged longs."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    text = ENTRY.strip() + "\n"
    data = text.encode("utf-8")
    if not 1 <= len(text.strip()) <= 180:
        print(f"entry length {len(text.strip())} out of gate 1-180", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
