#!/usr/bin/env python3
"""Writes a one-line Solana lowest-price prediction to entry.txt."""

import os
from pathlib import Path

MAX_CHARS = 180
ENTRY_TEXT = "SOL's next-24h low is $57.85: three straight lows at $58.54-$58.94 sit under every moving average, so one flush cracks the $58.02 shelf before the $57.14 lower band catches it."


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"ENTRY_TEXT length must be between 1 and {MAX_CHARS}"
    assert ENTRY_TEXT.strip(), "ENTRY_TEXT must not be blank"

    output_dir_str = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_str)
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    entry_path.chmod(0o644)

    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
