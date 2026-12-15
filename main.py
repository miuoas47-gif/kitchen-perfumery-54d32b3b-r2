#!/usr/bin/env python3
"""Write one short, beginner DIY perfume recipe inspired by public notes."""
import os
from pathlib import Path

RECIPE = (
    "Kitchen Perfumery — La Vie Est Belle-inspired (original, 30g eau de parfum)\n"
    "Top: blackcurrant 0.6g, pear 0.9g. Heart: iris 0.8g, jasmine 1.2g, "
    "orange blossom 0.9g. Base: praline 1.0g, vanilla 1.1g, patchouli 0.5g, "
    "tonka 0.6g. Use fragrance oils/accords sold for perfume; weigh into a "
    "clean glass bottle on a 0.01g scale.\n"
    "Add base first, then heart, then top; swirl 1 minute. Add 22.4g "
    "perfumer's alcohol (7.6g scent + alcohol = 30.0g, ~25% scent). Cap, "
    "shake gently, label/date. Rest dark/cool 14 days, shaking daily first "
    "week; if sharp, rest 7 more. Funnel into a spray bottle; use 1-2 "
    "sprays on wrists/neck.\n"
    "Safety: patch-test inner elbow 24h first; stop if irritated, keep off "
    "broken skin/eyes, flammable—away from flame.\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
