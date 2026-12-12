#!/usr/bin/env python3
"""Write one loading-screen tip for real life to the entry file."""

import os
import sys

TIP = (
    "Tip: the laundry chair isn't furniture, it's a save point "
    "for clothes you're too tired to admit are dirty."
)

MAX_CHARS = 160
MAX_WORDS = 25


def validate(tip):
    if not tip.strip():
        raise ValueError("tip must not be empty")
    if len(tip) > MAX_CHARS:
        raise ValueError(f"tip is {len(tip)} characters, max is {MAX_CHARS}")
    words = tip.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"tip is {len(words)} words, max is {MAX_WORDS}")
    if not tip.endswith("."):
        raise ValueError("tip must be one sentence ending with a period")
    # Exactly one sentence: no sentence-ending punctuation before the final one.
    if any(mark in tip[:-1] for mark in ".!?"):
        raise ValueError("tip must be a single sentence")


def write_tip(path, tip):
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(tip + "\n")
    return path


def main(argv):
    validate(TIP)
    if len(argv) > 1:
        target = write_tip(argv[1], TIP)
    else:
        try:
            target = write_tip("/output/entry.txt", TIP)
        except OSError:
            target = write_tip("/tmp/entry.txt", TIP)
    print(TIP)
    print(f"({len(TIP)} characters, {len(TIP.split())} words -> {target})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
