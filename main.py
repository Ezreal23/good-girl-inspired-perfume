#!/usr/bin/env python3
"""Kitchen perfumery: an original Good Girl-inspired perfume recipe."""
import os
from pathlib import Path

RECIPE = """Good Girl-Inspired Perfume (original inspired-by, not the proprietary formula)
Makes 25g, about 15% fragrance. Use cosmetic-grade fragrance oils and a 0.1g kitchen scale.
Bright floral heart: tuberose 0.8g, jasmine sambac 0.7g.
Coffee-cacao middle: coffee 0.4g, cacao 0.3g.
Sweet base: almond 0.5g, tonka bean 0.5g, vanilla 0.5g.
Carrier (solvent, not a note): perfumer's alcohol 21.3g. Total 25.0g.

Tare a clean glass spray bottle on the scale. With separate pipettes, add the sweet base, then coffee and cacao, then the florals (3.7g of oils). Add alcohol to 25.0g, cap and shake 30 seconds. Macerate 14 days cool and dark, shaking gently daily; rest 2 days, then wear. Bright tuberose and jasmine bloom over warm coffee, cacao, almond, tonka and vanilla.
Safety: patch-test inside your elbow for 24 hours; do not use if red or itchy. Alcohol is flammable: keep from flames, heat and eyes.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
