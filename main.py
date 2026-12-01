#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun text bounty entry.

Writes the tournament-champion one-line 1-star review of Planet Earth
to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The entry was chosen by an internal pairwise tournament over 20
candidate one-liners with genuinely different angles, each match judged
against the published judge brief in weight order:

1. reads as a 1-star review of Planet Earth (not a stray joke);
2. biggest laugh on a first read, from the observation itself;
3. specific, recognisable complaint about the planet;
4. tight one-liner, nothing wasted;
5. novel angle that still amuses on a second read.

Champion (107 characters, limit 159):

    1 star. No roof, regular asteroid fly-bys, and the last extinction
    event got five stars from the dinosaurs.

It wins because it is unmistakably a review of the planet (no roof,
asteroid fly-bys), its punchline — the dinosaurs awarding five stars to
their own extinction — is the most surprising turn of the field, it
plays with the review format itself, and it stays funny on a re-read.

Deterministic: the output is a fixed string, no randomness, no I/O
beyond writing the entry file, no network, Python 3.13 standard
library only.
"""

import os
import sys

ENTRY = (
    "1 star. No roof, regular asteroid fly-bys, and the last "
    "extinction event got five stars from the dinosaurs."
)

MAX_CHARS = 159


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(
            f"entry is {len(ENTRY)} characters, outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
