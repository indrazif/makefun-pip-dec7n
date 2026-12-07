#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are: one line a lost driver's GPS says.

Writes the line (1..200 characters, one line) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 200
LINE = (
    "In 500 feet, pass the same gas station for the fourth time. "
    "Please wave; the cashier has started waving back."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
