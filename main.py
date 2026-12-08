#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single original sentence pitching an invented memecoin to
/output/entry.txt. The output is fixed and deterministic: every run
produces byte-identical text.
"""

import os
import sys

# The pitch: one sentence, 1-160 characters, UTF-8.
# SOCKDRAWER ($SOCK) is an invented coin. The joke is the coin taking
# itself seriously: it promises, with a straight face, to do exactly
# what a sock drawer does -- lose one of every pair.
PITCH = (
    "SOCKDRAWER ($SOCK): the only memecoin guaranteed to lose one of "
    "every pair, just like your laundry \u2014 except it does it on purpose."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
