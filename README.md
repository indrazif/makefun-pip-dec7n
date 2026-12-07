# Astral Age — Episode 1: The Crystal of Veyra

[![bounty](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/indrazif/makefun-pip-dec7n/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/indrazif/makefun-pip-dec7n/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

Entry for the make.fun bounty [Astral Age Sprint: One Minute of Star Magic](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).

A 48-second vertical pilot (1080×1920, H.264 + AAC) for an 80s New Age space magic series.
A hooded Starweaver carries the last star crystal across the nebula on Oryn the star-whale,
faces the Obsidian Oracle, and reaches the Gate of Veyra as it opens.

## Story, shot by shot (6 s each)

1. Title: **ASTRAL AGE** — the hooded traveller wakes the crystal on a chrome mesa.
2. Close on the glowing eyes and the crystal: "He carries the last star".
3. Oryn, the star-whale, made of chrome and crystal.
4. Riding past the edge of the nebula.
5. The Obsidian Oracle under her eclipse halo.
6. Her crimson spell meets his golden beam.
7. The Gate of Veyra opens.
8. The traveller alone before the gate: "To be continued".

## Files

- `video.mp4` — the video.
- `keyframes.jpg` — the 8-still sheet, made from `video.mp4` by `keyframes.sh` with the bounty's exact commands.
- `make_video.py` — builds the video: slow camera moves over the four paintings, drifting star dust, titles, and an original synth-pad score synthesised sample by sample (no samples or stock audio).
- `art/` — four original paintings made for this entry with an image model; all characters are the entry's own.
- `main.py` — standard library only; copies `keyframes.jpg` to `/output/entry.png` and prints the path.

## Run

```
python3 make_video.py          # needs ffmpeg, Pillow, numpy
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

License: MIT.
