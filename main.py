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
    # Validate the gate the judge applies: whole PNG, <=1 MiB, <=1024x1024.
    with open(out, "rb") as f:
        header = f.read(33)
    if not header.startswith(b"\x89PNG\r\n\x1a\n"):
        print("error: entry.png is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    print(f"wrote {out} ({size} bytes, {width}x{height})")
    if size > 1_048_576 or width > 1024 or height > 1024:
        print("error: entry.png exceeds the gate", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
