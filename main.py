#!/usr/bin/env python3
"""Write the one-line pancake recipe entry to /output/entry.txt.

Rebuild after round 1 (rank 104/2015): the live line's cookability
gaps are closed without changing its trick. Salt is named, the egg
is split explicitly (1 yolk in the batter, the stiff white folded
in after the rest), and the portion is fixed at 60ml ladles so a
cook never guesses the pan load. Ratio 250g flour to 300ml
buttermilk, baking powder plus soda against buttermilk's acid,
10-minute rest, medium-low brown butter, flip when the bubbles
stay open. Standard library only, offline, identical every run.
"""

import os
from pathlib import Path

ENTRY = (
    "Mix 250g flour, 2t baking powder, ½t soda, 1T sugar, pinch salt "
    "with 300ml buttermilk, 1 yolk, rest 10min, fold in stiff white, "
    "fry 60ml ladles med-low in brown butter, flip when bubbles stay "
    "open."
)


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text of 1-200 chars, one line, no padding."""
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text.strip() == text, "entry has leading/trailing padding"
    assert text.strip(), "entry is only white space"
    for bad in ("\n", "\r", "\t"):
        assert bad not in text, f"entry contains {bad!r}"
    # One sentence only: a single closing period, no sentence break inside.
    assert text.endswith(".") and ". " not in text, "entry is not one sentence"
    # UTF-8 round-trip must be lossless (the ½ must survive byte-exact).
    assert text.encode("utf-8").decode("utf-8") == text


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)  # exact bytes, no trailing newline
    read_back = target.read_bytes()
    assert read_back == data, "read-back bytes differ from entry"
    assert len(read_back.decode("utf-8")) == len(ENTRY) == 197
    assert not read_back.endswith(b"\n")


if __name__ == "__main__":
    main()
