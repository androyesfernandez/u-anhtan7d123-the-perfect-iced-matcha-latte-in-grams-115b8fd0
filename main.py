#!/usr/bin/env python3
"""Write a short iced matcha latte recipe, measured in grams, to a text file.

The recipe is deliberately compact: ceremonial matcha whisked with warm
water, sweetened with honey, then layered over cold milk and ice. Every
ingredient is weighed so the drink can be repeated exactly at home.
"""

import os

ENTRY_TEXT = """Perfect Iced Matcha Latte
1) Sift 3g ceremonial matcha into a small bowl. Add 60g water at 75°C; whisk fast in a W motion for 20 seconds, until smooth and foamy, no dry specks.
2) Stir in 10g honey until dissolved.
3) Fill a tall glass with 100g ice and pour in 180g cold whole milk. Slowly pour the matcha over one cube so it layers on top.
4) Stir before drinking.
Tip: Keep matcha:water at 1:20; it stays vivid as the ice melts instead of turning pale."""

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Guard the contest window: the entry must be 1-500 characters."""
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry must be 1-500 characters, got {len(text)}")
    return text


def main():
    text = validate(ENTRY_TEXT)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
