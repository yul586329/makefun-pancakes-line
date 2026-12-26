#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: One-Line Recipe for the Perfect Pancakes."""

import os
from pathlib import Path

ENTRY = 'Whisk 2 cups flour, 2 tsp baking powder, 1 tsp soda; fold in 1 3/4 cups buttermilk, egg, melted butter, lumps in; rest 10 min; medium-low pan, flip when bubbles pop and stay open: lumps are lift.'
LIMIT = 200


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(m) for m in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
