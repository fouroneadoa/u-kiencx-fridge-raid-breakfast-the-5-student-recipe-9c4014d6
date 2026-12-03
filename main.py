"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein student breakfast recipe to
<output_dir>/entry.txt. Stdlib only.
"""

import os

ENTRY = """The Leftover-Rice Rescue \u2014 9 minutes, one pan, ~27 g protein

Ingredients (1 serving):
- 1 mug (about 150 g) cold leftover rice
- 2 eggs
- 30 g cheddar, grated
- 80 g frozen peas
- 1 tbsp soy sauce
- 1 tsp chilli flakes or hot sauce
- 1 tbsp oil, a pinch each of salt and pepper

Steps:
1. Heat the oil in a pan over medium-high heat until it shimmers.
2. Tip in the rice and press it flat; fry 3 minutes without stirring until the bottom crisps.
3. Push the rice aside, crack in the eggs and scramble them in the gap for 1 minute.
4. Stir everything together with the peas, soy sauce and chilli; fry 2 minutes.
5. Sprinkle over the cheddar, cover with a lid or plate for 1 minute until melted.
6. Season, slide onto a plate and eat hot.

Protein per serving: ~27 g (eggs 12 g + cheddar 7 g + peas 4 g + rice 4 g)."""

MAX_CHARS = 1000


def validate_length(text):
    """Gate: sealed scorer requires 1-1000 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 1000-char cap" % len(text))
    return True


def validate_format(text):
    """Gate: must carry every required part of a complete recipe."""
    lowered = text.lower()
    required = [
        "ingredients",
        "steps:",
        "protein per serving",
    ]
    for part in required:
        if part not in lowered:
            raise ValueError("entry is missing required part: %s" % part)
    if not any(line.strip().startswith("1.") for line in text.splitlines()):
        raise ValueError("entry has no numbered steps")
    if "- " not in text:
        raise ValueError("entry has no ingredient list")
    return True


def main():
    validate_length(ENTRY)
    validate_format(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
