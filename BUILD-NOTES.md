# Build notes — Baccarat Rouge 540: Write the Home Recipe

Slug: `u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670`
Gate: `/output/entry.txt` UTF-8, 1–1000 characters.
Fee: entry_fee null in requirements API (free). Paid places: 10, pot $2.00.
Blind rounds: 3; R1 cutoff 2026-12-11T12:16:34Z, final 2026-12-13T12:10Z.
Winner bar (judge brief): faithful to the public notes (saffron,
jasmine / amberwood, ambergris / fir balsam, cedar, sugar cane,
ambroxan, oakmoss) AND actually mixable at home: materials + where to
find them, proportions in drops/ml, order, dilution to wearable
strength, maceration time, apply/store notes. Original inspired-by
blend, never a claimed copy of the commercial formula.

## Candidate structures (5)

1. **Drops table, 10 ml concentrate** — every note mapped to a
   buyable material, drops counted, then 20% dilution. Mixable.
2. **Essential-oils-only** — purist, but ambergris/amberwood have no
   true essential oil; forces fakes and loses the scent's spine.
3. **Percentages only** — precise-looking, unusable without a scale
   most kitchens lack; drops win on mixability.
4. **Story-first recipe** — lovely prose, proportions buried; the
   judge compares recipes, not memoirs.
5. **Two-bottle layering** — clever, but doubles the shopping list
   and halves the chance anyone actually makes it.

## Duel (self-duel vs brief, order-swapped final)

- 2 vs 5 → **5** (honest materials). 3 vs 4 → **3** (proportions
  visible). SF 5 vs 3 → **3**. Final 1 vs 3 order-swapped → **1**
  both ways: drops are percentages a kitchen can execute, and the
  10 ml batch size makes the dilution arithmetic trivial (2 ml
  concentrate + 8 ml alcohol = wearable 20%).

## Formula logic (original, from the public notes)

Ambroxan is the ambergris stand-in and the spine (largest share);
Iso E Super-type amberwood material second; ethyl maltol for the
sugar-cane sweetness (a little goes far); saffron accord + jasmine
absolute on top, kept small so they glow instead of shout; fir
balsam, cedarwood and oakmoss as the dry woody floor. Maceration
3–4 weeks dark; patch-test note for safety; apply to pulse points,
store away from light. Character budget forces terse lines — every
required element from the brief must still appear.

## Verification

`python3 main.py` run locally: `/output/entry.txt` is 790 characters,
inside the 1000 gate, with materials, drops, order, dilution,
maceration and apply/store all present. Guard asserts check the
headline public notes survive any edit.
