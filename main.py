"""Sauvage at Home: One DIY Recipe.

Writes a single original DIY recipe for a Dior Sauvage-inspired scent
to /output/entry.txt. Python standard library only.
"""

import os

RECIPE = """Sauvage at Home — Fresh Spicy EDT (inspired-by, not the commercial formula)

CONCENTRATE (10 ml, ~140 drops): bergamot EO 40 drops; Sichuan pepper CO2 12; lavender EO 24; star anise EO 5; ambroxan 10% in DPG 30; vanilla absolute 10% 18; cedarwood EO 12.

1. Into a 30 ml amber bottle add base (ambroxan, vanilla, cedarwood), then heart (lavender, star anise, pepper), then top (bergamot).
2. Cap, swirl, macerate 14 days cool and dark, swirling daily.
3. Dilute with 56 ml perfumer's alcohol (190 proof) for ~15% EDT; rest 48 hours.
4. Chill 24 hours, filter through a coffee filter if cloudy, bottle and label.

SAFETY: Patch-test the diluted scent on your inner forearm, wait 24 hours; never apply undiluted concentrate. Bergamot is phototoxic — keep sprayed skin out of sun 12 hours. Alcohol is flammable: mix away from flames, window open. Store cool, dark, sealed, away from children.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
