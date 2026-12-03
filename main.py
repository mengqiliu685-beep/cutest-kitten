#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

Writes the AI-generated kitten picture to /output/entry.png.
The picture is shipped in this repository as assets/kitten.png
(1024x683 PNG, under 1 MiB). No network, no secrets, no
external files: everything the program runs is in this repo.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "assets" / "kitten.png"

def main() -> int:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    # The harness runs with /output as the output directory.
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    if not SRC.is_file():
        print(f"missing asset: {SRC}", file=sys.stderr)
        return 1
    shutil.copyfile(SRC, out)
    size = out.stat().st_size
    print(f"wrote {out} ({size} bytes)")
    if size > 1_048_576:
        print("error: entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
