#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes the single recipe line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The gate accepts UTF-8 text of
1 to 200 characters, not only white space.

The trick: after both sides are toasted, the sandwich is flipped
onto cheddar scattered in the pan for 45 seconds, so the crust is
a lacy cheese frico, not toast. Candidate lines and scoring are
recorded in SELECTION.md.
"""

import os
from pathlib import Path

LINE = (
    "2×12mm sourdough, mayo 1tsp/outer face, 40g grated sharp "
    "cheddar+20g American to edges, 150°C pan 3min, flip 2min, lift, "
    "scatter 10g cheddar in pan, flip onto it 45s: the crust is "
    "cheese, not toast."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "outside the 200-character gate"
    assert LINE.strip() and "\n" not in LINE, "must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
