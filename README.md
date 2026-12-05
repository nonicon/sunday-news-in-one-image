# Sunday News in One Image — 6 December 2026

[![Sunday News in One Image](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/nonicon/sunday-news-in-one-image/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/nonicon/sunday-news-in-one-image/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A single 1024×1024 newspaper front page that sums up the world's news of
**Sunday, 6 December 2026** — masthead "THE WORLD IN ONE PAGE", a lead
story, six story cards with flat pictograms, and a bottom news ticker.
Every story names its news source and the date 6 December 2026 on the
page itself. Everything is drawn in code; there are no photographs or
external artwork.

![The front page](entry.png)

## The day's stories

| Section | Story | Source |
| --- | --- | --- |
| Lead — Pakistan | Eight dead as gunmen seize hostages at Reko Diq mine | CNN |
| United States | Trump names Waltz as press secretary | CNN |
| Africa | Gambia counts votes after marble-ballot poll | Reuters |
| Middle East | US fighter jet downed over Strait of Hormuz | Associated Press |
| India | Modi joins police chiefs' conference | The Daily Jagran |
| Sport | Gukesh holds Sindarov in game eight | The Daily Jagran |
| Culture | Henna joins UNESCO heritage list | The Daily Jagran |

The ticker adds Indonesia's $194bn investment pipeline in Bali, KL Rahul
named India's ODI vice-captain, SpiceJet flights in doubt amid a cash
crunch, the China tunnel fire that killed 26 in Guangdong, and India
ranking 52nd in the first global governance index.

## How it works

- `render.py` — local build tool (Pillow). Draws the front page from the
  story list and writes `entry.png`. Deterministic: repeated runs produce
  byte-identical output. It also refuses to render a headline or
  standfirst that would wrap past two lines, so no text is ever clipped.
- `main.py` — the graded entrypoint. **Standard library only**: it copies
  the pre-rendered `entry.png` bytes to the output directory and verifies
  the PNG signature and dimensions with `struct`. The grader runs it with
  `python3 -P -s` and no third-party packages, so Pillow is never needed
  at grade time. It clears only the output directory's contents, never
  the directory itself.
- `entry.png` — the finished front page: 1024×1024, under 1 MiB.

## Run it

```sh
# Re-render the image (needs Pillow, local use only)
python3 render.py

# Run the entrypoint the way the grader does
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

- Competition: [u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
- Entry name: Sunday News in One Image — 6 December 2026
- License: MIT

## Sources

Stories were taken from the news reported on 6 December 2026 (CNN,
Reuters, Associated Press, The Daily Jagran).
