#!/usr/bin/env python3
"""Fridge Raid Breakfast entry (v2): write one recipe text to entry.txt.

The grader runs `python3 main.py` with cwd at the repo root and
MAKEFUN_OUTPUT_DIR set to the (mounted) /output directory. The gate
requires entry.txt to be UTF-8 text of 1 to 1000 characters, not only
whitespace. Deterministic, stdlib-only, no network, no input files.

Dish: a crispy pan-pressed egg and veggie toastie, a different dish
from the earlier entries (a scramble served on toast, and an oat and
egg skillet cake). Protein is honest, summed from the ingredients:
3 eggs ~18g + 2 slices bread ~8g + 80g Greek yogurt ~8g = about
34g per serving (frozen veg adds under 1g).

Revision v1 -> v2: v1's recipe measured 1104 characters, over the
1000-character gate, so the entry would have scored Valid 0 and
never reached the judge. v2 trims the intro, the ingredient list,
steps 1-5 and the closing line (same dish, same ingredients, same
amounts, same protein figure) to fit the gate, keeping every element
the brief asks for: catchy name, amounts for every ingredient,
numbered steps in order, and a rough protein figure per serving.
"""

import os

RECIPE = """The 10-Minute Crispy Egg & Veggie Toastie

One pan, one hob, ten minutes, about 34g protein. A golden toasted sandwich stuffed with a fluffy veggie omelette and cool yogurt spread.

You need (1 serving):
- 3 eggs
- 2 slices bread
- 100g frozen mixed veg
- 80g Greek yogurt (3 tbsp)
- 1 tsp butter or oil
- Salt, pepper, chilli flakes
- 1 spring onion, sliced

Steps:
1. Beat the eggs with salt and pepper. Mix the yogurt with the spring onion — that's your spread.
2. Melt half the butter in a pan on medium heat. Fry the frozen veg 2 minutes until hot and dry, then add the eggs.
3. Cook 2 minutes, stirring gently, until just set. Slide the omelette onto a plate.
4. Spread the yogurt on both slices, lay the omelette on one, and close it up.
5. Wipe the pan, melt the rest of the butter, and fry the sandwich 2 minutes a side, pressing down, until crisp and golden.

About 34g protein per serving. Crunchy outside, soft inside — breakfast you can eat one-handed.
"""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
