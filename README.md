# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/0xfari/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/0xfari/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page front page summing up the world's news of Thursday 3 December 2026: Kyiv (German embassy damaged as Russian strikes kill 24), Gaza (storm floods 20,000 tents), Türkiye (November inflation figures due, the 30% line in focus), chess (Gukesh v Sindarov, Game 8 of the world title match), and Sudan (UAE quits the peace talks). The image is drawn in code with PIL (`draw.py`, DejaVu fonts, no photos, no copied artwork) and shipped as `entry.png`; `main.ts` copies it to the output directory. Every story was date-checked against 3 December 2026 before it went on the page.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Re-render the image from scratch with `python3 draw.py`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=9z46ypvf&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
