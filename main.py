"""Write the iced matcha latte entry to /output/entry.txt."""

import os

MIN_CHARS = 1
MAX_CHARS = 500

ENTRY = """Ceremonial matcha 4g, water 50g at 75°C, cold whole milk 150g, honey 10g, ice 100g.
1. Sift matcha; whisk with 15g water to a lump-free paste (small whisk or fork), add rest, whisk ~20 seconds till frothy; stir honey in while warm.
2. Put ice and milk in a glass; pour matcha slowly over ice to layer; stir and drink.
Tip: 4g per 200g water-and-milk stays strong as ice melts."""


def check_gate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    return text


def main():
    check_gate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(path)
    print(f"chars={len(ENTRY)} bytes={len(ENTRY.encode('utf-8'))}")


if __name__ == "__main__":
    main()
