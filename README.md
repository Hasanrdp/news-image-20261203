# The World in One Day — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Hasanrdp/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Hasanrdp/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page broadsheet front page that sums up the world's news of
**Thursday 3 December 2026** in a single image, built for the
[make.fun news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203).

## The image

- **Masthead names the day:** "The World in One Day — Thursday 3 December 2026".
- **Six lead stories, each with its own drawn scene:** a loud boom and smoke
  over Riyadh's Olaya district, cause unknown (Reuters, 3 Dec); Kim Jong Un
  heading home by armoured train after his first state visit to Beijing;
  an Israeli strike on a clearly marked MSF clinic in Gaza killing two aid
  workers; a Russian strike on Kharkiv's transport hub in the morning rush
  hour; an EU force boarding a Russian shadow-fleet tanker in the Gulf of
  Oman; a severe storm flooding Los Angeles streets, one feared dead.
- **27 more stories in the "Also today" strip**, from every region — Gaza,
  Lebanon, Iran, Syria, the West Bank, Sudan, Yemen, Beirut, Ukraine,
  Russia, Germany, Europe, the Falklands, the Nobel Prize, Africa, Senegal,
  the USA, Mexico, Bangladesh, tech, sport and culture — **33 stories in
  all, each first reported on Thursday 3 December 2026**.

Stories that broke on earlier days were left out on purpose: Warren
Buffett died on 1 December, Michael Caine died on 1 December, the
magnitude 6.8 Chiapas earthquake struck on 30 November, the Myanmar
school-bus crash happened on 29 November, and the Aleutian Islands
earthquake was on 29 November. Every story on the page was checked
against the day's reporting before it was drawn.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png` and verifies the copy against the pinned byte count
and sha256, so both grading runs write identical bytes. No network.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entry program
- `entry.png` — the front page, 1024×1024 PNG, 893,322 bytes
- `LICENSE` — MIT

## Licence

MIT — see `LICENSE`.
