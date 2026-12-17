"""Write the iced matcha latte recipe entry.

The recipe is a single fixed text: gram quantities for ceremonial
matcha, water, milk, sugar and ice, a two-stage whisk (paste first,
then the remaining water) and a slow pour over iced milk so the
matcha layers on top. A ratio tip closes it.
"""

import os

RECIPE = (
    "Perfect Iced Matcha Latte: 3g ceremonial matcha, 45g water at 75°C, "
    "135g cold milk, 8g sugar, 95g ice. Sift matcha into a bowl; whisk in "
    "the sugar with 15g water to a lump-free paste, add the remaining 30g, "
    "then whisk fast in W strokes for 20 seconds until glossy with fine "
    "foam. Put ice and milk in a glass; pour matcha slowly over the ice "
    "so it layers green on top, then stir. Tip: 3g matcha to 135g milk "
    "(1:45) stays vivid—past 1:50 it turns pale and milky."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
