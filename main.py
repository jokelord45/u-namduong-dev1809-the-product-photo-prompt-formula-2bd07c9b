#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Gate: 1-780 UTF-8 characters, under 120 words. Stdlib only, deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "FORMULA: Studio photo of [PRODUCT + material/color], centered on "
    "[BACKGROUND: seamless color], [CAMERA ANGLE: 45° hero/flat-lay/eye-level], "
    "[LENS: 85mm f/8], [LIGHTING: softbox left + rim/fill], [one prop for scale], "
    "crisp label, true color, soft shadow, no hands, text or clutter, "
    "[STYLE: clean e-commerce hero]. Swap only the bracketed slots.\n"
    "EXAMPLE: Studio photo of a matte sage ceramic mug, centered on warm-cream "
    "seamless background, 45° hero angle, 85mm f/8, large softbox left + gentle "
    "rim light, three coffee beans for scale, crisp glaze, true color, soft shadow, "
    "no hands, text or clutter, clean e-commerce hero style."
)

MAX_CHARS = 780
MAX_WORDS = 120


def validate(text: str) -> None:
    if not text.strip():
        raise SystemExit("entry invalid: empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry invalid: {len(text)} characters > {MAX_CHARS}")
    if len(text.split()) >= MAX_WORDS:
        raise SystemExit(f"entry invalid: {len(text.split())} words, must be under {MAX_WORDS}")
    for slot in ("PRODUCT", "BACKGROUND", "CAMERA ANGLE", "LENS", "LIGHTING", "STYLE"):
        if f"[{slot}" not in text:
            raise SystemExit(f"entry invalid: missing [{slot} ...] slot")
    if "EXAMPLE:" not in text:
        raise SystemExit("entry invalid: missing filled example")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
