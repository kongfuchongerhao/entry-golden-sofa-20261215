#!/usr/bin/env python3
"""Write the golden-sofa denial entry to the output directory."""

import os
import sys
from pathlib import Path

ENTRY = "I have never seen that sofa before, and neither has the stuffing in my mouth."


def validate(text: str) -> str:
    """Return the entry unchanged if it is a single line of 1-280 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    return text


def main() -> int:
    try:
        entry = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    # An empty MAKEFUN_OUTPUT_DIR falls back to the default, like an unset one.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry + "\n", encoding="utf-8")

    print(entry)
    print(f"wrote {len(entry)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
