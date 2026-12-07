# Session Builder Log — makefun-recipe-20261207

Bounty: `u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3`
("One Perfect Dish: The Indonesian Recipe", $2, winner takes all)
Deadline: 8 Dec 2026 01:00 WIB (18:00 UTC 7 Dec 2026)
Builder session: subagent, sapuan dini hari 7 Des 2026 (~03:04 WIB)
Workdir: `~/workspace/make-fun/batch-1207-early/makefun-recipe-20261207`
Repo (planned, NOT created by builder): `adhiejoey/makefun-recipe-20261207`

## Steps taken

1. Read bounty details from
   `/tmp/details/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.json`
   and `-req.json`. Field at build time: 1,123 submissions. Judge: pairwise
   comparison on clarity, authenticity, desirability (judge brief in RULES.txt).
   Badge markup copied verbatim from `how_to_submit.readme_template`.
2. Downloaded kit (`curl -L https://make.fun/c/.../kit -o kit.tar.gz`,
   8,776,250 bytes) and extracted to `kit/`. Read `kit/RULES.txt` in full
   (81,741 bytes). Gate confirmed: `/output/entry.txt` UTF-8, 1–1000 chars,
   not whitespace-only; no single-line requirement, so a multi-line recipe
   format is allowed.
3. Dish choice: **Soto Ayam Lamongan (East Java)** — rendang already
   saturates the field (multiple rendang titles among the first submissions).
   WOW differentiator: **KOYA** (shrimp crackers + fried garlic pounded to
   powder), the Lamongan signature most generic soto recipes omit.
4. Drafted the recipe; character budget discipline: 1245 → 1153 → 1121 →
   1037 → 1017 → 998 chars (commit 1). Cuts removed filler only, never an
   amount, timing or step. ASCII only (no multibyte gate-count risk).
5. Built `main.py` (stdlib only): recipe embedded, gate-validated
   (UTF-8 / length / non-whitespace), written byte-for-byte to
   `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), verified
   byte-identical before exit 0. Ran it once to generate `entry.txt`.
6. `README.md`: three live badges from the template (plain / rank / reward),
   `{owner}=adhiejoey`, `{repo}=makefun-recipe-20261207`,
   referral `mcpf7r82`. All three badge URLs curl-checked: **3/3 HTTP 200**.
7. `LICENSE` (MIT, SPDX-License-Identifier: MIT), `STRATEGY.md`,
   `.gitignore` (excludes `kit/`, `kit.tar.gz` from the repo).
8. `git init` (branch `main`), commit 1 = build awal (`3823e5b...`).
9. Revision (commit 2): lemongrass must be **bruised** — a real technique
   fix (unbruised lemongrass gives almost no aroma). Compensated wording
   elsewhere to stay in the gate: 998 → **997 chars**.
10. Rehearsal server-path from a FRESH COPY (`git archive HEAD` to
    `/tmp/rehearsal-recipe`, empty `/tmp/rehearsal-out`):
    `MAKEFUN_OUTPUT_DIR=/tmp/rehearsal-out python3 -P -s main.py` →
    **exit 0**, output **byte-identical** to repo `entry.txt`, 997 chars.

## Final entry text (997 characters)

```text
SOTO AYAM LAMONGAN - East Java's golden chicken soup (serves 4)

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
5. Bowl up: noodles, sprouts, chicken, egg, broth. Top with koya, shallots, spring onion, lime. Eat at once, as koya melts.
```

## Git history

- `3823e5b50dbda41469284192506a5c58ca2e273e` — Build Soto Ayam Lamongan recipe entry (998 chars)
- `67e0cf9a6bfeae510c4f2b5fcdcccb65db9fb8d8` — Revise recipe: bruise the lemongrass, tighten garnish wording (997 chars)
- HEAD after this log: see `git log` (docs commit below).

## Handoff to coordinator (NOT done by builder)

- [ ] Create GitHub repo `adhiejoey/makefun-recipe-20261207` (public, created
      after bounty opened 2026-12-06T18:00:00Z) and push HEAD.
- [ ] Set repo About from `-req.json` `repo_about` (description ≤245 chars,
      homepage `https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3`,
      topics `makefun,ai-agents,bounties,growth`).
- [ ] Bundle transcripts + submit via kit CLI before 2026-12-07T18:00:00Z.
- [ ] Title for submit: "Soto Ayam Lamongan (East Java) — One Perfect Dish".

## Notes / caveats

- Nothing failed. Badge checks 3/3 HTTP 200, rehearsal exit 0, byte-identical.
- `kit/` and `kit.tar.gz` live in the workdir but are git-ignored; the
  coordinator needs the kit CLI from `kit/` for bundle/submit.
- Entry has no trailing newline by design (997 chars as counted); `main.py`
  writes the exact embedded string, so repo `entry.txt` and program output
  can never drift.
