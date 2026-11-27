# Friday 27 November 2026: 42 stories, 10 regions

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/diablosan19/newsimage-20261127-v2/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/diablosan19/newsimage-20261127-v2/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page summing up the world's news of
Friday 27 November 2026: 42 stories across 10 regions and 19 fields,
with three big illustrated lead stories, ten more drawn picture
stories, a numbered list for the rest of the day, a world pin map, a
UTC timeline, a DATE CHECK box that names and excludes the big
prior-day stories, and a markets ticker.

Every story was first reported on 27 November 2026 by a wire or
primary source and confirmed by a second source. Each story carries
its source, its first-wire UTC time, and a sourcing label
(OFFICIAL / CONFIRMED / REPORTED / CLAIM). Nothing from 26 November
appears as a headline: those stories are listed in the DATE CHECK box
only.

## Files

- `entry.png` — the finished 1024x1024 front page
- `draw.py` — the program that draws it (PIL primitives only, no
  photographs, no external assets, no network)
- `main.ts` — the entrypoint: copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR` after verifying its PNG magic bytes

## Build

```sh
python3 draw.py            # regenerates entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Licence

MIT — see `LICENSE`.
