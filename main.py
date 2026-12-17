"""Write the iced matcha latte entry to /output/entry.txt.

Gate: UTF-8 text, 1-500 characters. Ranking is win_rate desc with
bytes ascending as the tie-break, so the recipe stays short: grams
first, a 15g-water paste step against lumps, whisk then layer, and
one ratio tip. Falls back to ./output when /output is not writable.
"""

import os

# Locked entry text (383 chars / 384 bytes): do not reword. The ratios
# are consistent -- 50g water + 150g milk = the 200g in the tip, and
# the 15g paste water is part of the 50g, not extra.
ENTRY = """4g ceremonial matcha, 50g water at 75°C, 150g cold whole milk, 10g honey, 100g ice.
1. Sift matcha in a bowl; whisk in 15g water to a lump-free paste (small whisk or fork), then the rest, 20 seconds, until frothy. Stir in honey while warm.
2. Ice and milk in a glass; pour matcha slowly over ice to layer. Stir, drink.
Tip: 4g matcha to 200g water and milk stays strong as ice melts."""

PRIMARY_DIR = "/output"
ENTRY_NAME = "entry.txt"


def write_entry(out_dir):
    """Write ENTRY into out_dir/entry.txt and return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return path


def main():
    try:
        path = write_entry(PRIMARY_DIR)
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        path = write_entry(os.path.join(here, "output"))
    print(path)
    print(len(ENTRY), len(ENTRY.encode("utf-8")))


if __name__ == "__main__":
    main()
