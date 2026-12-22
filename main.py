#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the tree's single complaint line to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only.
"""

import os
import sys
from pathlib import Path

__all__ = ["LINE", "main", "validate"]

LINE = (
    "All night the presents leaned on me, the cat climbed me twice, "
    "nobody refilled my bowl, and I still held your star straight "
    "— so yes, the needles in your socks are my Christmas card."
)

MAX_CHARS = 200
ENTRY_NAME = "entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or fail loudly if it breaks the brief."""
    cleaned = line.strip()
    if cleaned != line:
        raise SystemExit("line must not carry surrounding whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"line length {len(line)} outside 1-{MAX_CHARS}")
    if any(ch in line for ch in ("\n", "\r", "\t")):
        raise SystemExit("line must be a single line with plain spaces")
    line.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    return line


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / ENTRY_NAME


def main() -> int:
    text = validate(LINE)
    payload = (text + "\n").encode("utf-8")
    if payload.decode("utf-8").rstrip("\n") != text:
        raise SystemExit("round-trip check failed; refusing to write")
    output_path().write_bytes(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
