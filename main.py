#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work entry.

Writes one line: an excuse a manager can actually be told. The
setup is a small courtesy everyone recognises, holding a door;
the turn reclassifies that courtesy as an invitation, and the
whole building accepts it. Deterministic, standard library only.
"""
import os
import sys

# Revised from a looser draft ("Sorry I'm late, I held the door
# open for one person and the entire building accepted the
# invitation."): "held the door" needs no "open", "whole" is how
# a person talks where "entire" is formal, and the colon gives
# the excuse its drum roll so the punchline lands sooner.
LINE = (
    "Sorry I'm late: I held the door for one person, and the "
    "whole building accepted the invitation."
)


def main() -> None:
    # Gate self-check: one line, 1-140 characters, not blank.
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
