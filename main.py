import os

ENTRY = """Good Girl, Inspired: A Kitchen Perfumery Recipe
Inspired-by only; 30.00g perfume, 20% concentrate, only the listed notes.
Top (1.60g): almond fragrance oil* 0.70g; coffee CO2 extract 0.90g.
Heart (2.00g): tuberose absolute 1.10g; jasmine sambac absolute 0.90g.
Base (2.40g): tonka bean absolute 0.90g; cacao absolute 0.80g; vanilla absolute 0.70g.
Perfumer's alcohol 24.00g (6.00g + 24.00g = 30.00g).
1. Gloves on, weigh (0.01g scale) into clean glass: base, heart, then top. Warm thick absolutes in lukewarm water, no direct heat; stir till blended.
2. Stir in alcohol slowly; amber bottle, cap, label date/ingredients.
3. Macerate/cure 4 weeks cool/dark; shake daily week 1, then weekly. Decant clear liquid off sediment.
4. Patch-test finished perfume inside elbow; wait 24h, stop if irritated. *Supplier-diluted almond fragrance oil only, within its stated limit—never bitter-almond essential oil. Don't ingest, use on broken skin, or spray near eyes/flame; keep from heat/children.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
