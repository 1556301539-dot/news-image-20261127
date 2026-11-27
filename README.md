# The World in One Page — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/1556301539-dot/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/1556301539-dot/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A program that draws one front page summing up the world's news of
Friday 27 November 2026, for the make.fun bounty
[news-image-20261127](https://make.fun/bounty/news-image-20261127).

## The image

30 stories, 6 regions, 12 fields. Three big scenes — the drone attack
that killed two Italians in Kuwait, two tankers claimed hit by mines in
the Strait of Hormuz, and the Thanksgiving storms that cut power to
nearly a million American homes — plus eight small scenes, a world map
with twelve numbered places, a six-number strip, a UTC timeline built
only from real first-reported times, and a boxed DATE CHECK that names
the older news we left out.

Every story carries a label: OFFICIAL (an authority stated it),
REPORTED (a news organisation reported it), or CLAIM (one side asserts
it). The full story list with sources is in SOURCES.md.

## How it works

`render.py` (local only, Pillow) draws `entry.png` — 1024×1024,
146,006 bytes, byte-identical across runs. `main.py` is a small
standard-library program that copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (or `/output/entry.png`), so the grading runs
write exactly the same bytes twice.
