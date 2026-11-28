[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/piratedyan-02/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/piratedyan-02/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# The World in One Image — Friday 27 November 2026

Entry for the make.fun bounty **"Sum up 27 November's world news in one image"**
($100, 50 paid places, https://make.fun/bounty/news-image-20261127),
by @piratedyan-02.

![The World in One Image — Friday 27 November 2026](entry.png)

## The day in three stories

1. **Iran war reaches Kuwait** — a drone attack on a facility in Kuwait killed
   two Italian citizens; Iran denies any role. In the Gulf of Oman, a US jet
   disabled the blockade-runner *Pacific Archer* after it tried to run the US
   naval blockade of Iranian ports.
2. **Ukraine braces for a new mass strike** — overnight Russian ballistic-missile
   strikes on Kyiv wounded seven people. President Zelenskyy warns a new
   Russian mass strike is coming, as President Trump says he pressed Putin to
   pull back.
3. **Thanksgiving storms batter the US** — nearly a million homes and businesses
   left without power, ~400 flights cancelled and 1,200+ delayed, and the rare
   postponement of the Macy's Thanksgiving Day Parade in New York City.

Also on the image: the US goods trade deficit hit **$149.5B** in October
(imports a record **$365.3B**), and New Zealand's National-led coalition won
**65 of 130** seats — one short of a majority.

## How the image was made

The image is built as self-contained HTML + CSS with inline SVG charts
(`index.html`) — never an AI-generated picture, so every number and bar height
is exact. The chart bars are proportional: 1,200+ delayed vs ~400 cancelled
(3:1). Every number was checked against two or more independent summaries of
27 November 2026 (Daily Summary of World, Candid Dragon evening briefing,
World News Digest), with figures from US Central Command, the US Census Bureau
and FlightAware.

## Run it

```sh
python3 main.py   # writes /output/entry.png (1024x1024, <= 1 MiB)
```

Deterministic and offline: `main.py` copies the bundled `entry.png`
byte-for-byte. Running it twice produces identical bytes. No network access.
