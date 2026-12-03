# 3 December 2026 in One Image

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Mitselwixel/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Mitselwixel/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A newspaper front page that sums up Thursday 3 December 2026 in a single
image: five stories that defined the day, drawn from scratch with Pillow —
no downloaded photos, every visual element drawn in code.

## The five stories

1. **Kyiv under fire** — Russian drones struck Kyiv's historic centre all
   day; 25 people were killed across Ukraine, the German embassy was
   damaged and the UK ambassador's residence was hit. Toll updates were
   first reported in the early hours of 3 December. *Sources: BBC News,
   Reuters, The New York Times, 2–3 Dec 2026.*
2. **224 dead off Mauritania** — A migrant boat carrying people from
   Senegal to Spain's Canary Islands capsized near Nouadhibou; the
   confirmed death toll rose to 224, reported on 3 December. *Sources:
   IOM / UN News, 2 Dec 2026; BBC News, 3 Dec 2026.*
3. **Kim heads home** — Kim Jong Un ends his first state visit to China
   in 44 years, pledging closer ties with Xi Jinping, and returns to
   Pyongyang on Thursday 3 December. *Sources: CSIS, 2 Dec 2026;
   Clash Report, 1 Dec 2026; Yonhap via BBC.*
4. **122 bodies in Cape Town** — Police confirm 122 bodies recovered in
   a funeral-parlour fraud investigation; families were given wood ash
   instead of their loved ones' remains. Announced 2 December.
   *Sources: BBC News, Cape Times, 2 Dec 2026.*
5. **EU boards shadow tanker** — EU naval forces board the sanctioned
   tanker *Soufia 1* in the Arabian Sea — a first for Operation
   ATALANTA — and find it sailing without any flag. Announced
   2 December. *Sources: EUNAVFOR Operation ATALANTA, Naval News,
   Associated Press, 2 Dec 2026.*

Two leads from the first screening were checked and **rejected**: Warren
Buffett died on Tuesday 1 December, and the Pentagon's confirmation of
China's orbital weapons test was also 1 December — both are 1 December
stories, not 3 December news, so they were replaced by the Cape Town and
EU boarding stories above.

## The image

`entry.png` (1024×1024, under 1 MiB) is a front page: a masthead dated
**3 DECEMBER 2026**, a lead panel on Kyiv with a drawn skyline and blast,
and four panels for the other stories, each with its own hand-drawn
illustration — waves and a capsized boat, an armoured train, a memorial
candle, and a tanker under a boarding helicopter.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3, standard library only, no network) copies `entry.png`
into the output directory. `render.py` (Pillow, build-time only) redraws
the image from scratch: `python3 render.py`.

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
