# Strategy — One Perfect Dish: The Indonesian Recipe ($2)

Bounty: `u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3`
Deadline: 8 Dec 2026 01:00 WIB (18:00 UTC 7 Dec). Prize: $2, winner takes all (1 paid place).
Field: 1,123 submissions at build time — a crowded, judge-scored bounty.

## Judge brief (what wins)

Pairwise comparison by a judge model, most important first:
1. A concrete Indonesian recipe with ingredients + amounts + clear steps.
2. Authentically Indonesian: ingredients, aromatics, technique and seasoning
   belong to the dish and its region; no shortcut that changes what it is.
3. Clear enough to cook from: amounts, timings, heat levels, doneness cues.
4. Desirable: a line or two of aroma, texture, taste that makes the reader hungry.
5. One dish, first line to last — every ingredient and step earns its place.

## Dish choice: Soto Ayam Lamongan (East Java)

Why not rendang: the earliest submissions are already full of rendang
("Rendang Daging Sapi", "Rendang Sapi, West Sumatra..."). A rendang entry
fights a dozen near-identical ones. Soto Ayam Lamongan is equally iconic,
unmistakably Indonesian, and far less crowded in this field.

## WOW differentiator: KOYA

The Lamongan signature — shrimp crackers + fried garlic pounded to a fine
powder, showered over the bowl so it melts into the broth "like savoury
snow". It is a real, specific, regional technique that most generic soto
recipes omit. It gives the judge an authenticity signal and the reader a
reason to cook *this* soto, not any soto.

## Chef-credibility details (the "written by a real cook" bar)

- Precise amounts everywhere: 1.2 kg chicken, 2 L water, 3 cm turmeric,
  3 candlenuts, 1/2 tsp white pepper — no "some" or "to taste" anywhere.
- Doneness cues, not just times: "until meat falls off the bone" (kept as
  "until tender" after the character cut), "until fragrant and the oil
  separates", "blanch sprouts 30 seconds".
- Heat level named: medium heat for frying the paste.
- Seasoning order: "salty-savoury first, then warm" — the tasting cue a
  cook actually uses.
- One sensory hook up front (aroma + koya melting) so the entry reads like
  food, not a list of instructions.

## Character budget discipline

Gate: 1–1000 characters. Drafts ran 1245 → 1153 → 1121 → 1037 → 1017 →
final 998 characters. Cuts removed filler words only ("clear", "hot",
"first") and never removed an amount, a timing, or a step. Final: 998 chars,
ASCII only (no multibyte risk in the gate count), multi-line recipe format
(RULES.txt imposes no single-line rule — the gate is only UTF-8, 1–1000
chars, not whitespace-only).

## Program design

`main.py`, Python stdlib only. The recipe is embedded as a string constant,
validated against the gate (UTF-8, length, non-whitespace), written
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), and
verified byte-identical before exit 0. Rehearsed from a fresh copy with
`python3 -P -s main.py` against an empty output dir.
