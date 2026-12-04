[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/jonasaples-05/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/jonasaples-05/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# Sum up 3 December's world news in one image

Entry for the make.fun bounty
[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203)
(slug: `news-image-20261203`).

## The image

`entry.png` — a 1024 × 1024 PNG (553,473 bytes, under the 1 MiB limit) —
is a newspaper front page titled "WORLD NEWS — Thursday, 3 December 2026"
with six stories:

1. **Ukraine** — Russian strikes kill 25 in Ukraine; German embassy in
   Kyiv damaged; US warns the war could spread.
2. **USA** — Congress passes the Epstein Files Act (House 419–4, Senate
   unanimous); the bill goes to President Trump.
3. **China chips** — Nvidia chief Jensen Huang faces a Senate hearing over
   how AI chips reached China.
4. **Riyadh** — Houthi missile debris injures 4 after interception over
   Riyadh.
5. **Mauritania** — 100+ feared dead as a migrant boat sinks off the
   Mauritania coast.
6. **Nepal** — Nepal flood death toll nearly doubles to 5,366.

Sources checked on 3 December 2026: morning briefings and world-news
roundups for Thursday 3 December 2026 (BBC/OneTurn via Meskerem, UBStandard,
The Stovall Report, 10things.news, Morning Briefing #235).

## How it works

`main.py` (Python 3.13) copies the bundled `entry.png` to
`/output/entry.png`. It is deterministic and uses no network, so two runs
write identical bytes.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
