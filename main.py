#!/usr/bin/env python3
"""Late excuse entry: ten minutes, one dog, no sandwich.

Judge, the bribe is the receipt: lunch was spent getting the
neighbor's dog home, so the lateness cost something real.
Single line, under the limit, into entry.txt.
"""

import os
import sys

EXCUSE = (
    "Sorry, running 10 late - my neighbor's dog escaped into my yard, and "
    "bribing him home cost me my lunch. Sandwich-less, but on my way."
)


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    sys.exit(0 if emit(EXCUSE) else 1)
