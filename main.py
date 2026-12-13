#!/usr/bin/env python3
"""Write the make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = (
    "BTC closes Friday Dec 18 at $47,400. Holiday weeks mean thin order "
    "books, so one ordinary seller moves price more than usual."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry text must be 1 to 280 characters"
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
