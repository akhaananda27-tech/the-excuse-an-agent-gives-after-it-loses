#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Reads the single-line excuse from entry.txt next to this script and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (or ./output/entry.txt
when the variable is unset). Standard library only.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    line = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry.txt must be 1-200 characters, got {len(line)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
