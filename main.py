import os

ENTRY = """4g ceremonial matcha, 50g water at 75°C, 150g cold whole milk, 10g honey, 100g ice.
1. Sift matcha in a bowl; whisk in 15g water to a lump-free paste (small whisk or fork), then the rest, 20 seconds, until frothy. Stir in honey while warm.
2. Ice and milk in a glass; pour matcha slowly over ice to layer. Stir, drink.
Tip: 4g matcha to 200g water and milk stays strong as ice melts."""

def main():
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)
    print(len(ENTRY), len(ENTRY.encode("utf-8")))

if __name__ == "__main__":
    main()
