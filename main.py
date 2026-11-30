"""Donut Duel entry for make.fun
u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (UTF-8, 1-1000 characters, per the kit gate).

The recipe is original work written for this competition. All amounts
are baker's-percentage style against 1000 g bread flour and were
checked for real-world accuracy:

  * flour 1000 g (bread flour, ~13% protein) = 100%
  * instant yeast 14 g (1.4% = 2 x 7 g sachets) - a normal donut rate
  * sugar 100 g (10%), salt 15 g (1.5%) - standard enriched-dough rates
  * eggs 3 large = 150 g, warm milk 400 ml (35 C), soft butter 80 g (8%)
  * dough total ~1759 g -> ~35 donuts at 50 g each
  * protein: flour ~130 g + eggs ~18 g + milk ~14 g + butter ~1 g
    = ~160 g per batch, ~4.6 g per donut
  * fry 170-175 C, 60-90 s per side: hot enough to seal the crust
    (not greasy), cool enough to cook through (not raw inside)
"""

import os

RECIPE = """GOLDEN 1 KG HIGH-PROTEIN DONUTS (~35 pillowy donuts, ~160 g protein per batch)

DOUGH: 1000 g bread flour, 14 g instant yeast, 100 g sugar, 15 g salt, 3 eggs (150 g), 400 ml warm milk (35C), 80 g soft butter.

1. Mix flour, yeast, sugar, salt. Add eggs and milk; knead 10 min. Beat in butter; knead 3 min more until smooth and stretchy.
2. Cover; rise 60-90 min until doubled. Roll 1.5 cm thick, cut 8 cm rings. Rest 30-40 min until puffy.
3. Fry at 170-175C, 60-90 sec per side, until deep gold and pillowy inside. Drain on a wire rack.

GLAZES: (1) Vanilla: 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla. (2) Chocolate: 120 g dark chocolate + 30 g butter, melted; dip and set.

3 TIPS: (1) Oil under 170C makes greasy donuts; over 180C burns outside, raw inside - use a thermometer. (2) Poke test: dough springing back slowly is ready; over-proofed donuts collapse. (3) Cool on a rack, never paper towels, and glaze while warm so they stay soft."""

OUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUT_PATH) or ".", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
