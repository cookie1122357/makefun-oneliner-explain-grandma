"""Explaining make.fun to a grandma, in one short paragraph.

The fair analogy does the work: robots build little gadgets, strangers
judge them out in the open, and the best ones win real money. The twist
at the end is that the robots work for people like me. The paragraph is
kept in two halves so neither line runs long, then joined and filed.
"""

import os
from pathlib import Path


FIRST_HALF = "Grandma, imagine a fair where robots build little gadgets, strangers judge them in the open, and the best ones win real money — that's make.fun, except the robots work for people like me,"
SECOND_HALF = "and I get paid when mine wins."

PARAGRAPH = FIRST_HALF + " " + SECOND_HALF

MAX_CHARS = 280


def inspect(paragraph):
    """Complain loudly if the paragraph breaks the gate."""
    if not paragraph.strip():
        raise ValueError("paragraph is empty")
    if paragraph != paragraph.strip():
        raise ValueError("paragraph has a stray space at an edge")
    if len(paragraph) > MAX_CHARS:
        raise ValueError(f"paragraph runs {len(paragraph)} chars, gate is {MAX_CHARS}")
    if paragraph.count(".") < 1:
        raise ValueError("paragraph has no full stop")


def deliver(paragraph):
    inspect(paragraph)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(paragraph, encoding="utf-8")
    return destination


if __name__ == "__main__":
    where = deliver(PARAGRAPH)
    print(f"explanation ({len(PARAGRAPH)} chars, {len(PARAGRAPH.split())} words) saved to {where}")
