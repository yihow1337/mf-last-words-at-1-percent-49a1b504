#!/usr/bin/env python3
"""Write the competition artifact: a phone's last words at 1% battery.

The line lives beside this file in entry.txt and is copied out verbatim, so
the program is deterministic by construction: same bytes on every run.
"""

import os
import sys
from pathlib import Path

ARTIFACT_NAME = "entry.txt"
MAX_CHARS = 200


def output_dir() -> Path:
    """$MAKEFUN_OUTPUT_DIR when set and non-empty, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> int:
    source = Path(__file__).resolve().parent / ARTIFACT_NAME
    # Trailing newlines only: the line itself is never touched.
    text = source.read_text(encoding="utf-8").strip("\r\n")

    # The gate: UTF-8, 1 to 200 characters, not only whitespace.
    if not text.strip() or len(text) > MAX_CHARS:
        print("refusing to write an invalid artifact", file=sys.stderr)
        return 1

    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / ARTIFACT_NAME
    dest.write_text(text, encoding="utf-8", newline="")

    print(f"wrote {dest} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
