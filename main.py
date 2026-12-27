#!/usr/bin/env python3
"""Salted-ladle stack: emit the R2 one-line pancake recipe.

Round 1 placed 104/2015, so this rebuild keeps the proven trick
(stiff white folded in after the rest, brown butter, bubbles that
stay open) and closes the gaps a cook would trip on: salt is named,
the yolk is counted, and the ladle is sized at 60ml. Nothing here
touches the network; the same bytes land on every run.
"""

import os as _os
import re as _re
from pathlib import Path as _Path

LINE = (
    "Mix 250g flour, 2t baking powder, ½t soda, 1T sugar, pinch salt "
    "with 300ml buttermilk, 1 yolk, rest 10min, fold in stiff white, "
    "fry 60ml ladles med-low in brown butter, flip when bubbles stay open."
)
_SENTENCE = _re.compile(r"^[^.!?]+\.$")


def _check(text):
    """Reject anything the sealed gate would refuse, before writing."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"recipe runs {len(text)} chars, gate allows 1-200")
    if text != text.strip() or not text.strip():
        raise ValueError("recipe carries padding or is blank")
    if any(mark in text for mark in ("\n", "\r", "\t")):
        raise ValueError("recipe must stay on a single line")
    if not _SENTENCE.match(text):
        raise ValueError("recipe must be exactly one sentence")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("recipe does not survive a UTF-8 round-trip")
    # The R2 fixes must never silently drop out of the line again.
    for token in ("pinch salt", "1 yolk", "60ml ladles", "bubbles stay open"):
        if token not in text:
            raise ValueError(f"recipe lost its {token!r} detail")


def emit():
    """Validate, write entry.txt byte-exact, then prove the read-back."""
    _check(LINE)
    folder = _Path(_os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")
    (folder / "entry.txt").write_bytes(payload)
    landed = (folder / "entry.txt").read_bytes()
    if landed != payload:
        raise ValueError("entry.txt on disk differs from the recipe")
    if len(landed.decode("utf-8")) != 197 or landed.endswith(b"\n"):
        raise ValueError("entry.txt must hold 197 chars, no trailing newline")


if __name__ == "__main__":
    emit()
