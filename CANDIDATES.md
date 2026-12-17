# Candidates — iced matcha latte in grams (e2)

Gate (kit RULES.txt): `/output/entry.txt` UTF-8, 1-500 characters, not
only whitespace. Ranking columns: win_rate desc, interval desc, valid
desc, bytes (Size) asc — smaller text wins the byte tie-break.

Judge criteria, in order: (1) short simple DIY recipe in grams,
ceremonial matcha + water + milk + sweetener, whisking + layering
steps, one temperature or ratio tip; (2) grams clear and balanced,
followable; (3) short and simple, no unnecessary ingredients or
steps; (4) whisking and layering order clear without guessing;
(5) one specific, accurate temperature or ratio tip. Garnish ignored.

## Measured candidates (char/byte)

- A paste+fork+ratio tip, long version: 458/459. Loses byte tie-break.
- B paste+fork+temperature tip, long version: 439/441. Dropped.
- C no paste, W motion: 444/445. Dropped.
- D paste+fork+ratio tip: 410/411, compressed by cutting function
  words only to the final 383/384. SHIPPED as e2.
- E paste+fork+temperature tip, compressed: 388/390. Its tip repeats
  the 75°C already in the ingredients line; D's ratio tip adds new
  information instead.

Incumbent e1 was 396 char / 399 byte and opened with a title carrying
no grams. e2 opens with the full gram list, adds the 15g-water paste
step against lumps, names a small whisk or fork (no chasen needed),
keeps the same ratios (4g matcha, 50g water, 150g milk, 10g honey,
100g ice; 50+150=200g matches the tip), and is 13 char / 15 byte
shorter.

Final entry text is embedded verbatim in `main.py`; see
`TEST_RESULTS.md` for the quality audit against the paid cutoff.
