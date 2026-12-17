# Audit judged e2 — matcha latte grams

Bounty u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0, paid 5, blind round 2026-12-17T08:02Z, deadline 2026-12-18T00:02Z.

## Kit limits, verified from RULES.txt + competition.yaml
- Gate: /output/entry.txt UTF-8, 1-500 characters, not only whitespace. No one-line rule.
- Ranking columns: win_rate desc, interval low/high desc, valid desc, bytes (Size) ASC. Smaller text wins the byte tie-break.
- Judge criteria in order: (1) short simple DIY recipe in grams, ceremonial matcha + water + milk + sweetener, whisking + layering steps, one temperature or ratio tip; (2) grams clear and balanced, followable; (3) short and simple, no unnecessary ingredients or steps; (4) whisking and layering order clear without guessing; (5) one specific, accurate temperature or ratio tip. Garnish ignored.

## Numbers to beat
- Paid-5 cutoff estimated winrate 0.70-0.88.
- Incumbent e1: 396 char / 399 byte, calibrated prediction 0.58, gap -0.12..-0.30, predicted rank 8-22. Outside paid 5.
- Internal tournaments do not predict judged finals; calibrated prediction is capped at 0.60 without a real round score (judged calibration -0.12..-0.30).

## Measured candidates (char/byte)
- A paste+fork+ratio tip, long: 458/459. Loses byte tie-break, dropped.
- B paste+fork+temperature tip, long: 439/441. Dropped.
- C no paste, W motion: 444/445. Dropped.
- D paste+fork+ratio tip: 410/411, compressed by cutting function words only to the final 383/384.
- E paste+fork+temperature tip, compressed: 388/390. Tip repeats the 75°C in the ingredients line; D's ratio tip adds new information.

## Final e2 vs incumbent, per judge criterion
Local run: /output/entry.txt is 383 char / 384 byte, gate 1-500 passes. Against incumbent: -13 char, -15 byte.
- Criterion 1: exact grams in the first line, all five ingredients including ice and honey as sweetener, whisking and layering explicit, one Tip line. Incumbent opened with a title carrying no grams. e2 wins the first screen.
- Criterion 2: incumbent ratios kept exactly, 4g matcha, 50g water, 150g milk, 10g honey, 100g ice. No false claim: 50+150=200g matches the tip, the 15g paste is part of the 50g water, honey stirred while warm so it dissolves, 75°C below the bitter 80°C+ range.
- Criterion 3: same two numbered steps, 15 bytes shorter. The paste sub-step is paid for by cutting the title and function words. Wins bytes and the tie-break.
- Criterion 4: 15g paste first against lumps, rest of the water whisked 20 seconds until frothy, tool named (small whisk or fork, no chasen needed), ice and milk first, matcha poured slowly over ice to layer. Incumbent named no tool and had no anti-lump step.
- Criterion 5: ratio tip 4g per 200g water and milk with a real reason, flavour stays strong as ice melts and dilutes. Incumbent's temperature tip repeated a number already in step 1.

## Calibrated prediction
- Raw internal estimate 0.82 is not a prediction; internal tournament is not a final predictor.
- Judged calibration -0.22 (band 0.12-0.30), cap 0.60 without a real round score.
- Point prediction 0.60 (range 0.58-0.60), up 0.02 from incumbent 0.58 for fuller screening coverage and fewer bytes, not because the gap closed.
- Gap to cutoff 0.70-0.88: -0.10 to -0.28. Still below the paid line.
- Predicted rank 7-20 in a field of 40-100, outside paid 5. A paid place would come from a small field, not from the calibrated number.
- What changes the number: the blind round score at 2026-12-17T08:02Z replaces the cap.

## Verdict
SHIP e2 over the incumbent: stronger at screening (grams first line, paste-whisk-layer order right, tool named, no false claim, reasoned ratio tip) AND 15 bytes shorter. Prediction stays outside paid 5 on calibrated numbers, gap -0.10..-0.28, predicted rank 7-20.
