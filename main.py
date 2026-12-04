#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one line.

Writes a single original one-line money plan to entry.txt.
Fully deterministic: the line is a hard-coded constant, no randomness,
no time, no network, no environment dependence. Output bytes are
identical on every run.
"""

import os
import sys

ENTRY = (
    "Spend $15 on car soap, sponges and a bucket and $10 on flyers, "
    "wash cars door to door for $15 each starting today; four cars a day "
    "for five days turns $25 into $300, and if nobody books, wash two "
    "cars free for reviews, then charge."
)


def main() -> int:
    line = ENTRY
    if not line.strip() or not 1 <= len(line) <= 240:
        print(
            f"error: entry must be 1-240 non-blank characters, got {len(line)}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
