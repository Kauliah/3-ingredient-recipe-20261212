#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Exactly three ordinary, buyable ingredients do all the work:
skin-on chicken thighs, a lemon, and green olives. No extra
ingredients are named.

The elevating trick is patience, not shopping: leaving the thighs
skin-down and completely untouched for 12 minutes renders their own
fat and crisps the skin properly, instead of tearing it by moving
the pieces too soon. Flipping them and braising briefly with sliced
lemon and green olives then turns the pan juices glossy and briny --
the kind of sharp, savoury sauce that makes a plain weeknight
chicken dish taste like bistro cooking.

Exact quantities and exact timings are given so the line is a real,
cookable recipe tonight, not a vague promise.
"""

import os
from pathlib import Path

ENTRY = (
    "Crisp 4 skin-on chicken thighs skin-down untouched 12 minutes; "
    "flip, add 1 sliced lemon, 100g green olives, braise 10 minutes "
    "to glossy bistro-briny juices."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {output_path}:")
    print(ENTRY)


if __name__ == "__main__":
    main()
