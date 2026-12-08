#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, spoken by a GPS unit to a driver who is lost,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local runs).
Standard library only. Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

LINE = (
    "You have arrived at your destination, which is a cornfield "
    "60 miles from your wedding, so please enjoy the corn."
)


def main() -> None:
    # Self-check: the gate accepts 1-200 UTF-8 characters, not only
    # whitespace. Fail loudly here rather than emit an invalid entry.
    text = LINE.strip()
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 200, "entry line outside the 1-200 char gate"
    assert text == LINE, "entry line must not gain or lose whitespace"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write the bare line, no trailing newline: fewer bytes wins the
    # exact-tie break, and the artifact is exactly the joke.
    target.write_bytes(encoded)


if __name__ == "__main__":
    main()
