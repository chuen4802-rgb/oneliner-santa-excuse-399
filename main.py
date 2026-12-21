#!/usr/bin/env python3
"""Write Santa's one-line late-delivery excuse."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late, love\u2014the reindeer spotted your inflatable Santa "
    "and insisted we stop for a family photo."
)
MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry() -> None:
    """Fail loudly if the line ever drifts outside the competition gate."""
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line")


def main() -> None:
    validate_entry()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
