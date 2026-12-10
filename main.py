"""Baccarat Rouge 540: Write the Home Recipe — entry program.

Writes one short DIY recipe (max 1000 characters) to
/output/entry.txt. Zero dependencies.
"""

import os

RECIPE = (
    "Baccarat Rouge 540, inspired-by home blend (10 ml concentrate)\n"
    "Materials (perfumery suppliers / online aroma shops): ambroxan "
    "10% solution, Iso E Super, saffron accord, jasmine absolute "
    "10%, ethyl maltol 10%, fir balsam, cedarwood oil, oakmoss "
    "absolute 10%, perfumer's alcohol.\n"
    "Blend in this order, swirling between additions: 90 drops "
    "ambroxan, 60 Iso E Super, 12 ethyl maltol, 10 saffron, 8 "
    "jasmine, 8 cedarwood, 6 fir balsam, 4 oakmoss. Rest 48 hours.\n"
    "Dilute 2 ml concentrate into 8 ml perfumer's alcohol (20%, "
    "wearable). Macerate 3-4 weeks in a dark cupboard, shaking "
    "gently twice a week; the saffron-jasmine glow settles into "
    "the amber-woody base.\n"
    "Patch-test first. Spray pulse points, not clothes; store cool "
    "and dark. Original blend from the public notes, not the "
    "commercial formula."
)


def main() -> None:
    # Gate guard: fail loudly rather than emit an invalid entry.
    assert 1 <= len(RECIPE) <= 1000, "entry must be 1-1000 characters"
    assert RECIPE.strip(), "entry must not be only whitespace"
    for note in ("ambroxan", "saffron", "jasmine", "oakmoss"):
        assert note in RECIPE, f"public note missing: {note}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
