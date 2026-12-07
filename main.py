#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are: one line a lost driver's GPS says.

v2 — sharper than v1 ("Same Gas Station, Fourth Time", R1 rank 13/3,070,
score 707,089). R1 board around us: rank 8 "Following-the-blue-Honda"
(specific named object), rank 10 "GPS asks the driver for directions"
(role reversal), rank 15 "The Farmer Is Your Dad Now" (absurd consequence).
The brief prizes the calm chirpy GPS voice, the confident wrong turn and
the cheerful reroute right after the missed exit — so v2 keeps the GPS
voice ("Recalculating"), a concrete distance, a confident wrong turn at
a named landmark, and an absurd specific consequence (a farmer who has
already named the driver). No lake/cornfield cliche: the public feed is
full of those.

Writes the line (1..200 characters, one line) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 200
# v2 line: 134 characters, one line, GPS voice throughout.
LINE = (
    "Recalculating. In 300 feet, turn left at the cow. "
    "The farmer has been expecting you since Tuesday, "
    "and he has already named you Kevin."
)
# The farmer has waited since Tuesday; Kevin is his name for you now.
NAMED_BY_FARMER = "Kevin"


def main() -> None:
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    assert NAMED_BY_FARMER in LINE, "the farmer's name for you must stay in the line"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
