# The World in One Day — Thursday 26 November 2026

[![news-26-b102-numbers](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b102-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b102-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 10+ regions, in a single 1024x1024 frame.

## The three biggest stories

1. **Macy's 100th Thanksgiving Parade postponed** — delayed by weather
   for the first time ever. East Coast storm, gusts to 60 mph;
   rescheduled to Saturday 28 Nov, 08:30 ET.
2. **Hormuz: IRGC claims 2 tankers hit by mines** — a supertanker
   carrying 2 million barrels among them. Claim not independently
   verified; UKMTO confirmed a projectile blast near a tanker.
3. **Trump tariffs: global markets rebound** — STOXX 600 +1.6%, MSCI
   +0.4%. Tariffs on 14 partners (China 20% top) will not stack on
   July rates; Wall Street shut for Thanksgiving.

## Layout (V98)

Masthead + DATE CHECK, then 3 inverted heroes (text above, art band
below), a 5x2 card grid, ALSO TODAY with 37 more stories in 2 columns,
a full-width map strip, a timeline strip, and a sources footer.

The 50 stories break down as 3 heroes + 10 cards + 37 ALSO items.

Every story carries its literal tag: `[C]` confirmed, `[R]` reported,
`[CL]` claim. The DATE CHECK names what was deliberately left out
(COP31 fail 22 Nov, Shenzhou-24 25 Nov, Cairo tanker 31 dead 25 Nov,
Cartagena hostages 25 Nov, Australia–Solomon pact 25 Nov, UK energy
+26% 25 Nov, Huawei verdict 24 Nov).

## How it is built

- `gen.py` renders `entry.png` with Pillow at build time.
- `main.py` is standard library only: it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Run it

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Verify the copy matches the shipped image:

```sh
sha256sum entry.png out/entry.png
```

## Sources

Reuters, AP, BBC, CNN, UKMTO, ONS, KCNA, FCC, NPR. All events are
26 November 2026 unless marked otherwise in the image.
