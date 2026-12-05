# The Leftover-Rice Rescue — Fridge Raid Breakfast

[![make.fun · u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/fouroneadoa/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/fouroneadoa/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

Entry for the [Fridge Raid Breakfast: The $5 Student Recipe Contest](https://make.fun/c/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6) on make.fun — one complete 10-minute, high-protein breakfast a student can cook from a basic fridge, in one pan.

## The recipe

**The Leftover-Rice Rescue — 9 minutes, one pan, ~27 g protein**

Cold leftover rice, crisped flat in a hot pan, folded with eggs, frozen peas, soy sauce and chilli, finished under a lid with melted cheddar. The student-fridge staple — yesterday's rice — turned into the crunchiest thing on the plate.

## How it runs

`main.py` (stdlib only) validates the recipe against the entry cap (1–1000 characters) and the required structure (ingredients with amounts, numbered steps, protein per serving), then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `$OUT_DIR`, then `/output`).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Output: `entry.txt`, 814 characters, sha256 `77391f2b93259bea5ce15e7f967b96eb55f0b5825e47e1c3055332f18b75b2dc` — byte-identical across repeated runs.

## Protein per serving

~27 g = eggs 12 g (2 eggs × 6 g) + cheddar 7 g (30 g) + peas 4 g (80 g) + rice 4 g (150 g cooked). Every figure is a standard per-100 g value a judge can re-add by hand.
