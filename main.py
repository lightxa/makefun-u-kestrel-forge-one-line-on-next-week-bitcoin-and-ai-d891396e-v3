#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny prediction sentence to entry.txt.

The program is fully deterministic and uses only the Python standard
library. It performs no network access and reads no input files: the
entry text is assembled from fixed fragments defined below, then
checked against the competition gate before it is written out.
"""

import os
import sys


# Gate limits from the competition kit (RULES.txt, "The gate").
MIN_CHARS = 1
MAX_CHARS = 280

# The three beats of the prediction, kept as separate fragments so the
# sentence is assembled deliberately rather than pasted as one blob.
# Beat 1: the setup -- what the agents do, and how synchronised it is.
SETUP = "Next week 100,000 AI agents all buy Bitcoin in the same millisecond"

# Beat 2: the swing -- the price rockets, then gives it all back.
SWING = "pushing it to $150,000 by lunch and back to $90,000 by dinner"

# Beat 3: the punchline -- why the reversal happens.
PUNCHLINE = "because not one of them read the second paragraph of the news"


def build_entry() -> str:
    """Assemble the prediction sentence from its three beats.

    The setup ends in a comma because the swing is a participial
    phrase continuing the same sentence; the punchline follows after
    a single space and the sentence closes with one full stop.
    """
    parts = [SETUP, SWING, PUNCHLINE]
    sentence = parts[0] + ", " + parts[1] + " " + parts[2] + "."
    return sentence


def check_gate(text: str) -> list[str]:
    """Self-check the entry against the competition gate.

    Returns a list of problems; an empty list means the text passes:
    UTF-8 encodable, 1 to 280 characters, not only whitespace, and a
    single sentence (exactly one sentence terminator, at the end).
    """
    problems: list[str] = []

    if not text.strip():
        problems.append("entry is blank")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            f"entry is {len(text)} characters, outside {MIN_CHARS}-{MAX_CHARS}"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8")
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not text.rstrip().endswith("."):
        problems.append("entry is not a single sentence")
    return problems


def main() -> int:
    """Build the entry, gate-check it, and write entry.txt."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = build_entry()

    problems = check_gate(entry)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)

    print(f"wrote {len(entry)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
