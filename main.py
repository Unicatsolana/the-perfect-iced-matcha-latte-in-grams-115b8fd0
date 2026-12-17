import os

ENTRY = """4g ceremonial matcha, 50g water at 75°C, 150g cold whole milk, 10g honey, 100g ice.
1. Sift matcha in a bowl; whisk in 15g water to a lump-free paste (small whisk or fork), then the rest, 20 seconds, until frothy. Stir in honey while warm.
2. Ice and milk in a glass; pour matcha slowly over ice to layer. Stir, drink.
Tip: 4g matcha to 200g water and milk stays strong as ice melts."""


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return path


def main():
    try:
        path = write_entry("/output")
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        path = write_entry(os.path.join(here, "output"))
    print(path)
    print(len(ENTRY), len(ENTRY.encode("utf-8")))


if __name__ == "__main__":
    main()
