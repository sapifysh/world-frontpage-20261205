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
  summing up the world news of Saturday 5 December 2026 — 55 stories
  (3 drawn lead scenes, 5 big-number cards, 47 in brief), every story
  sourced, a stat strip (55 stories · 10 regions · 30 sources · 14 fields),
  a UTC timeline of the day, a world map with the day's story locations,
  and a date-check box separating 5 December's news from earlier events.
- `generate.py` — the program that drew `frontpage.png` (Python + Pillow).

v2 of this entry keeps v1's layout and leads; the content was strengthened
against the live leaderboard (Ukraine's all-day power cuts promoted to a
big-number card; Delhi summit, Azov plant and Pokrovsk briefs added).
