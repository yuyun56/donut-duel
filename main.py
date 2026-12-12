#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head — make.fun entry.

Writes one beginner-cookable donut recipe to /output/entry.txt:
exact ingredient amounts, a step-by-step method with times and
temperatures, and a brown-butter miso caramel glaze.
"""

import os
import re

ENTRY = """Brown-Butter Miso Caramel Donuts (makes 12)
Dough: 500g bread flour, 7g instant yeast, 50g sugar, 8g fine salt, 240ml warm milk (40C), 2 eggs, 60g soft butter.
1. Whisk flour, yeast, sugar and salt; add milk and eggs and knead 5 minutes, then knead in the butter for 5 more minutes until smooth and elastic.
2. Cover and rise 60 minutes, until doubled. Roll 1.5cm thick, cut 8cm rings (re-roll scraps once), rest 30 minutes on a floured tray until puffy.
3. Heat 5cm neutral oil to 175C. Fry 3-4 at a time, 60-75 seconds per side, until deep golden; drain on a rack. Keep the oil between 170-180C so they cook through without greasiness.
Glaze: melt 100g butter until the solids turn nutty brown, whisk in 150g brown sugar, 60ml cream, 1 tbsp white miso and a pinch of salt; simmer 1 minute until glossy.
Dip the warm donuts in the glaze, finish with flaky salt, and eat within 2 hours while the centres are still pillowy."""

# Conservative recipe gate: a full cookable recipe inside 1000 chars.
MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text: str) -> None:
    """Gate: UTF-8 text, 1-1000 chars, not only whitespace; the recipe
    must carry exact amounts, times, a frying temperature and a glaze."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    for needle in ("500g", "175C", "60 minutes", "Glaze:"):
        if needle not in text:
            raise ValueError(f"recipe is missing {needle!r}")
    if not re.search(r"\d+\s*(g|ml|tbsp)\b", text):
        raise ValueError("recipe must give exact ingredient amounts")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
