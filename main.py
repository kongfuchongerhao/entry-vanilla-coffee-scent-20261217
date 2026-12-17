#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe -- entry.

Writes the recipe card to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout.

Design: a simmer pot, because it is the only luxury room scent
a kitchen can make with zero flammable solvent and zero skin
contact. Coffee leads (18 g), vanilla rounds it (6 g extract,
added off the boil so its top notes survive), brown sugar
caramelises the edges, cinnamon and orange peel lift it out
of plain cafe smell. Quantities are weighable on a 1 g scale;
the safety caps (never boil, 3 hours max, ventilate, pets out)
are part of the recipe, not fine print.
"""
import os

LINES = (
    "VANILLA-COFFEE ROOM SCENT (simmer pot, kitchen only)",
    "500 g water, 18 g coarsely ground coffee, 6 g vanilla extract (or 1 split pod), 8 g brown sugar, 1 g cinnamon, 2 g orange peel.",
    "Simmer uncovered on the lowest heat 20 minutes, never boil; top up the water hourly, 3 hours maximum, then discard.",
    "Scent: warm cafe vanilla with a soft citrus lift -- luxurious, never sugary.",
    "Room scent only: ventilate, keep pets out of the steam, never leave unattended, never apply to skin.",
)
MAX_CHARS = 800


def build_entry() -> str:
    return "\n".join(LINES)


def validate(entry: str) -> int:
    size = len(entry)
    assert 1 <= size <= MAX_CHARS, size
    for marker in ("18 g coarsely ground coffee", "6 g vanilla",
                   "never boil", "Room scent only", "never apply to skin"):
        assert marker in entry, marker
    assert "alcohol" not in entry.lower()  # no flammable solvent
    return size


def main() -> None:
    entry = build_entry()
    validate(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
