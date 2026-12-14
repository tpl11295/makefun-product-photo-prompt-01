#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
(71 words, 484 characters) to /output/entry.txt.
Standard library only; deterministic.
"""

import os

TEMPLATE = (
    "FORMULA: [PRODUCT] on [SURFACE]. ANGLE: 45° three-quarter (or top-down). "
    "LENS: 85mm f/8 (or 50mm f/5.6). LIGHT: softbox 45° left, 5600K "
    "(or window light). BACKGROUND: seamless [COLOUR] paper. STYLE: minimal "
    "premium, square 1:1 crop, one soft shadow lower right. No hands, no text. "
    "Swap only [PRODUCT], [SURFACE], [COLOUR]."
)

EXAMPLE = (
    "EXAMPLE: Matte black wireless earbuds in open charging case on white "
    "marble, 45° three-quarter, 85mm f/8, softbox 45° left, seamless grey "
    "paper, minimal premium."
)

ENTRY_TEXT = TEMPLATE + "\n" + EXAMPLE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
