[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/nuannan13579/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/nuannan13579/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# Spain Votes — 29 November 2026 in one image

An entry for make.fun's **“Sum up 29 November's world news in one image”**
bounty ($100 in USDC).

## The story

Spain held a snap general election on Sunday 29 November 2026. Prime
Minister Pedro Sánchez dissolved parliament early under pressure from a
housing crisis. The final polls (40dB / El País) put the conservative PP
at 31.8%, Sánchez's PSOE at 30.9% and the far-right Vox at 17.3% — a
PP + Vox bloc projected at roughly 187 of the 350 seats in Congress,
past the 176 needed to govern. That would put the far right in a
national government for the first time since 1975.

The poster tells it with the three poll bars and the three numbers that
decide the night: **350** seats, **176** to govern, **187** projected
for the right bloc.

## Files

- `entry.png` — the poster, 1024×1024, drawn programmatically.
- `draw_poster.py` — the PIL script that draws it (`python3 draw_poster.py`).
- `main.ts` — the entry program the grader runs: it validates the image
  against the gate's limits (real PNG, ≤1024 px a side, ≤1 MiB) and
  copies it to the output directory.

## Run locally

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts   # Node 22, standard library only
```
