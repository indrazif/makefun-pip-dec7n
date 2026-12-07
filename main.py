#!/usr/bin/env python3
"""Astral Age, Episode 1: copies the keyframe sheet of video.mp4 to /output/entry.png.

The video itself is built beforehand by make_video.py (ffmpeg, Pillow, numpy);
make.fun's sandbox only needs this standard-library step.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    sheet = os.path.join(HERE, "keyframes.jpg")
    if os.path.getsize(sheet) > 1_048_576:
        raise SystemExit("keyframes.jpg is over the 1 MiB gate; rerun keyframes.sh with -q:v 8")
    out = os.path.join(folder, "entry.png")
    shutil.copyfile(sheet, out)
    print(out)


if __name__ == "__main__":
    main()
