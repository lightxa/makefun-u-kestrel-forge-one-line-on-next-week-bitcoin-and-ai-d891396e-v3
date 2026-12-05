#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents (variant 3).

Writes a single-sentence prediction to /output/entry.txt and validates
the competition gate before writing: UTF-8 text, 1 to 280 characters,
one sentence, not only whitespace.

Mechanism (genuinely different from variant 1's dip-selling strike and
variant 2's unionize-and-refuse-to-trade angle): a synchronized herd
stampede. One hundred thousand AI agents all buy Bitcoin in the same
millisecond, rocketing the price up and then panic-selling it straight
back down, because not one of them read the second paragraph of the
news. The deadpan twist is that the smartest machines on earth lose
money the same way humans do: by skimming the headline.
"""

import os
import sys

ENTRY = (
    "Next week 100,000 AI agents all buy Bitcoin in the same "
    "millisecond, pushing it to $150,000 by lunch and back to $90,000 "
    "by dinner because not one of them read the second paragraph of "
    "the news."
)

MAX_CHARS = 280


def validate(text):
    """Check the gate: 1-280 chars, non-blank, exactly one sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 280 limit" % len(text)
        )
    # One sentence: exactly one sentence-terminating mark, at the end.
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    return True


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    print(ENTRY)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("gate failed: %s" % exc, file=sys.stderr)
        sys.exit(1)
