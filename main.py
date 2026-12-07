#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete Indonesian recipe - Soto Ayam Lamongan (East Java) -
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters,
not only whitespace. This program validates that gate itself, then
copies the recipe byte-for-byte and verifies the copy before exiting 0.

Standard library only.
"""

import os
import sys

RECIPE = """SOTO AYAM LAMONGAN - East Java's golden chicken soup (serves 4)

Turmeric, lemongrass and fried garlic rise off golden broth, koya melting in like savoury snow.

INGREDIENTS
Broth: 1 chicken (1.2 kg), 2 L water, 3 lemongrass (bruised), 4 cm galangal, 3 bay leaves, 2 tsp salt, 1 tsp sugar.
Paste: 8 shallots, 4 garlic, 3 cm turmeric, 2 cm ginger, 3 candlenuts, 1 tsp coriander, 1/2 tsp pepper.
Serve: 200 g vermicelli, 100 g bean sprouts, 2 boiled eggs, spring onion, 1 lime, sambal, fried shallots.
KOYA: 50 g shrimp crackers + 3 fried garlic, pounded.

STEPS
1. Simmer chicken with lemongrass, galangal, bay 40 min until tender; skim. Lift out, shred.
2. Fry blended paste in 3 tbsp oil on medium heat 5 min, until fragrant and oil separates.
3. Stir paste into broth; simmer 15 min. Season salty-savoury.
4. Soak vermicelli 5 min in hot water; blanch sprouts 30 seconds.
5. Bowl up: noodles, sprouts, chicken, egg, broth. Top with koya, shallots, spring onion, lime. Eat at once, as koya melts."""


def main() -> int:
    # Gate validation on the exact text that will be written.
    data = RECIPE.encode("utf-8")  # raises if not valid UTF-8
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 1000:
        print(f"gate fail: {len(text)} characters (need 1-1000)", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    # Reject control characters (except newline/tab) - they are invisible
    # junk in a text entry and can break the house checks.
    bad = sorted({c for c in text if ord(c) < 32 and c not in "\n\t"})
    if bad:
        print(
            "gate fail: control characters present: "
            + ", ".join(f"U+{ord(c):04X}" for c in bad),
            file=sys.stderr,
        )
        return 1
    # A recipe entry must carry both required sections, not just a blurb.
    for section in ("INGREDIENTS", "STEPS"):
        if section not in text:
            print(f"gate fail: missing required section: {section}", file=sys.stderr)
            return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    # Verify the copy is byte-identical before reporting success.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("gate fail: output is not byte-identical to the recipe", file=sys.stderr)
        return 1

    print(f"wrote {out_path}: {len(text)} characters, UTF-8, byte-identical")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
