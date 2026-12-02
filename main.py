#!/usr/bin/env python3
"""Entry for One Pack, One Seriously Upgraded Bowl (u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4).

Writes the recipe (max 1000 characters) for the judge to /output/entry.txt:
one pack of instant noodles, fully upgraded with exact amounts, timed steps,
two variations and three tips. No network, no randomness: every run writes
the same text so both graded runs match byte for byte.
"""
from pathlib import Path

LINE = """Cheesy Miso Butter Ramen, one pack. Broth boost: 600 ml water, 1 tbsp white miso, 1 tsp toasted sesame oil, 1 smashed garlic clove, 2 ginger slices, 1 tsp soy sauce. Protein: 100 g chicken thigh, sliced thin. Veg: 40 g shredded cabbage, 60 g spinach, 30 g carrot coins. Egg: 1 soft-boiled 6.5 min, halved. Toppings: 15 g scallion, 1 nori sheet, 1 tbsp fried shallots, 5 g butter, 15 g cheddar. Steps: simmer chicken with garlic and ginger 8 min, skim. Whisk miso, soy, sesame oil in the bowl. Add noodles plus seasoning, boil 3 min. Last 1 min: cabbage, carrot, spinach. Pour over the miso mix, finish with butter, cheddar, egg, scallions, nori, shallots. Variations: swap chicken for 80 g firm tofu plus 1 tsp white pepper; kimchi version: fry 40 g kimchi in the butter first. Tips: pull noodles 30 s under pack time so they finish in broth; never boil the miso, it kills the aroma; warm the toppings on the plate so the bowl stays hot and nothing goes soggy."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
