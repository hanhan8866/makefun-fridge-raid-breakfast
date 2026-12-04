#!/usr/bin/env python3
"""Fridge Raid Breakfast: Crispy Breakfast Fried Rice.

Writes the complete recipe text to /output/entry.txt, exactly as
written, no trailing newline, UTF-8.
"""
import os

RECIPE = """Crispy Breakfast Fried Rice — 1 serving, 8–10 min, ~23g protein, about $1.55.

Ingredients:
- 3/4 cup cold cooked rice ($0.20)
- 2 eggs ($0.60)
- 1/2 cup drained canned black beans ($0.40)
- 1/4 cup frozen peas ($0.20)
- 2 tsp oil, 2 tsp soy sauce ($0.15)

Steps:
1. Heat oil in a pan over medium-high, break up the rice, press into the pan and leave 2 min to crisp.
2. Add beans and peas; stir-fry until the rice is hot through and the peas are cooked, about 3 min.
3. Push everything aside, scramble the eggs in the cleared side until set, then toss with the soy sauce.

Rice safety: leftover rice is safe only if cooled quickly and refrigerated within 1 hour; reheat only once, until piping hot. Costs are for the amounts used, not whole packs."""


def check_recipe(text):
    """Gate: 1-1000 characters of non-blank text."""
    if not text.strip():
        raise SystemExit("recipe is blank")
    total = len(text)
    if total > 1000:
        raise SystemExit("recipe is %d chars, over the 1000 gate" % total)


def main():
    check_recipe(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
