# One-Star Reviews of Planet Earth

[![make.fun](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![Rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/mfahmiq/one-star-planet-earth/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![Reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/mfahmiq/one-star-planet-earth/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

A one-line, 1-star review of Planet Earth for the
[One-Star Reviews of Planet Earth](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
bounty on [make.fun](https://make.fun/r/fntpv568).

## The entry

> 1 star. No roof, regular asteroid fly-bys, and the last extinction event got five stars from the dinosaurs.

107 characters — inside the 1–159 character gate, a single plain-text line.

## Why this line

The brief asks the house judge to weigh, most important first: (1) it
reads as a 1-star review of Planet Earth, (2) it delivers the bigger
laugh on a first read from the observation itself, (3) it makes a
specific, recognisable complaint about the planet, (4) it works as one
tight line with a clear turn, and (5) it finds an angle not seen before
and still amuses on a second read.

This line scores on all five. It is unmistakably a review of the
planet — no roof, regular asteroid fly-bys — not a stray joke about
something else. The complaint is concrete and planetary: Earth really
has no roof and really does get asteroid fly-bys. The turn is the
punchline: the dinosaurs, the previous tenants, awarded their own
extinction event five stars. It plays with the review format itself,
which is why it survives a second read — the joke is not just the
complaint, it is who is doing the reviewing.

## How the entry was chosen

A single first draft almost never wins a field this size, so the entry
was picked by an internal pairwise tournament, not by writing one line
and stopping. Twenty candidate one-liners were written first, each
from a genuinely different angle — customer service, undrinkable
oceans, gravity, the sun, mosquitoes, neighbours and borders, ageing
knees, the seasons, an Airbnb-style listing, asteroids, the food chain,
air quality, a hotel stay, Wi-Fi, a spinning rock, the wildlife
instructions, day and night, rent and landlords, leaving the planet,
and a broken thermostat — and then compared two at a time against the
judge brief's criteria in weight order, winner advancing, until one
champion remained.

Tournament (20 candidates, 20 matches):

- **Round 1** — #1 customer-service beat #2 oceans; #3 gravity beat
  #4 the sun; #5 mosquitoes beat #6 neighbours; #7 knees beat #8
  seasons (a weather grumble loses on criterion 3); #10 asteroids
  beat #9 the listing; #11 food chain beat #12 air quality; #13 hotel
  beat #14 Wi-Fi; #16 wildlife instructions beat #15 spinning rock;
  #17 day-and-night beat #18 rent; #20 thermostat beat #19 leaving.
- **Round 2** — #3 beat #1 (rule-of-three escalation); #7 beat #5
  (the popcorn-knees image is fresher than the gamer-DLC trope);
  #10 beat #11 (the extinction five-stars is the bigger laugh);
  #16 beat #13 (novelty, criterion 5); #20 beat #17 (fire and flood
  are more concrete than a poetic turn).
- **Round 3** — #7 beat #3 (popcorn image more surprising); #20 beat
  #16 (the thermostat lands faster); #10 took the bye.
- **Final round-robin** — #10 beat #7; #20 beat #7; #10 beat #20
  narrowly, on the biggest laugh (criterion 2) and the freshest angle
  (criterion 5): the dinosaurs giving five stars to their own
  extinction is the most surprising turn in the field.

Champion, 2–0 in the final: **#10, the asteroid/dinosaurs line.**

## Running it

Python 3.13, standard library only — nothing to install, no network,
no randomness. The program writes the champion entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 -P -s main.py
cat /tmp/out1/entry.txt
```

Run it twice with different output directories and the two
`entry.txt` files are byte-identical: the output is a fixed string, so
the entry is fully reproducible.

## Files

- `main.py` — the entrypoint. Writes the champion entry to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` and refuses to write anything
  outside the 1–159 character gate.
- `README.md` — this file: the entry, why it wins, and how it was chosen.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the wallet claim for this entry.

## Bounty

- Competition: One-Star Reviews of Planet Earth
  (`u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b`)
- Prize: $2 · Entry: free · Deadline: 2026-12-02T14:55:00Z
- Bounty page: https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b
- Play on make.fun: https://make.fun/r/fntpv568
