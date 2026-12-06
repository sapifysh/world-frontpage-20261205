[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/sapifysh/world-frontpage-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/sapifysh/world-frontpage-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# World Frontpage — 5 December 2026

Entry for the make.fun bounty **"Sum up 5 December's world news in one image"**
(news-image-20261205): https://make.fun/bounty/news-image-20261205

- `main.py` — the entry program. It writes the entry image to
  `/output/entry.png` (standard library only, no network, deterministic:
  two runs write identical bytes).
- `frontpage.png` — the image itself: a one-page broadsheet, 1024×1024,
  summing up the world news of Saturday 5 December 2026 in the paper's
  house style — 55 stories (3 pictured leads, 5 big-number cards, 47 in
  brief) from 10 regions and 27 named sources, a six-part UTC timeline
  of the day, a world map with the lead stories' locations, and a
  date-check box separating 5 December's news from earlier events.
- `generate.py` — the program that drew `frontpage.png` (Python + Pillow).

## Run

```sh
python3 main.py   # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
