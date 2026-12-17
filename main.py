"""Write the perfect iced matcha latte recipe (in grams) to entry.txt.

The recipe text is fixed. It specifies gram quantities for ceremonial
matcha, water, milk, sugar and ice, a two-stage whisk (a lump-free
paste first, then the remaining water), and a slow pour over iced
milk so the matcha layers on top before stirring. A ratio tip closes
it: 3g matcha to 135g milk stays vivid, past 1:50 it turns pale.
"""

import os
import tempfile

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
MAX_ENTRY_CHARS = 500
OUTPUT_MODE = 0o644

RECIPE = (
    "Perfect Iced Matcha Latte: 3g ceremonial matcha, 45g water at 75°C, "
    "135g cold milk, 8g sugar, 95g ice. Sift matcha into a bowl; whisk in "
    "the sugar with 15g water to a lump-free paste, add the remaining 30g, "
    "then whisk fast in W strokes for 20 seconds until glossy with fine "
    "foam. Put ice and milk in a glass; pour matcha slowly over the ice "
    "so it layers green on top, then stir. Tip: 3g matcha to 135g milk "
    "(1:45) stays vivid—past 1:50 it turns pale and milky."
)


def validate_recipe(text: str) -> None:
    """Fail loudly if the entry would break the length gate."""
    if not text:
        raise ValueError("recipe text is empty")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"recipe is {len(text)} characters, over the "
            f"{MAX_ENTRY_CHARS}-character limit"
        )


def write_entry(out_dir: str, text: str) -> str:
    """Write text to <out_dir>/entry.txt atomically; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    final_path = os.path.join(out_dir, OUTPUT_FILENAME)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the temp file 0600; set the final mode before
        # the atomic replace so entry.txt is never briefly unreadable.
        os.chmod(tmp_path, OUTPUT_MODE)
        os.replace(tmp_path, final_path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    return final_path


def main() -> None:
    validate_recipe(RECIPE)
    # An empty MAKEFUN_OUTPUT_DIR is as unusable as an unset one.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    write_entry(out_dir, RECIPE)


if __name__ == "__main__":
    main()
