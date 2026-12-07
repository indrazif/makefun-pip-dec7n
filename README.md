# Turn Left at the Cow — GPS one-liner v2

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/indrazif/makefun-pip-dec7n/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/indrazif/makefun-pip-dec7n/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Bounty: [The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52) — one line of dialogue in the voice of a GPS unit speaking to a driver who is completely lost. 3 paid places ($1 / $0.60 / $0.40), final Tue 8 Dec 18:20 WIB.

## The line (134 characters, one line)

> Recalculating. In 300 feet, turn left at the cow. The farmer has been expecting you since Tuesday, and he has already named you Kevin.

## Why v2 beats v1

v1 — "In 500 feet, pass the same gas station for the fourth time. Please wave; the cashier has started waving back." — scored R1 **rank 13/3,070 (707,089)**, outside the 3 paid places. Its setup is third-person narration, not GPS voice, and it is about repetition rather than a wrong turn.

v2 follows the judge brief exactly: the calm chirpy GPS voice ("Recalculating"), a confident wrong turn (turn left at the cow), a concrete number (300 feet), a named person (Kevin), and an absurd specific consequence (the farmer has been expecting you since Tuesday and already named you). The R1 board around us confirms the pattern: rank 8 "Following-the-blue-Honda" (specific named object), rank 10 "GPS asks the driver for directions" (role reversal), rank 15 "The Farmer Is Your Dad Now" (absurd consequence). v2 stacks all three. It avoids the lake/cornfield clichés the public feed is full of.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## License

MIT — see [LICENSE](LICENSE).
