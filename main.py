#!/usr/bin/env python3
"""Write the 27 November 2026 world-news infographic to /output/entry.png.

Deterministic and offline: the image is bundled in this repo as
``entry.png`` (built from the self-contained ``index.html`` with inline SVG
charts, so every number and bar height is exact) and is copied byte-for-byte
to the output path. No network access, no timestamps, no randomness.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, output_dir / "entry.png")


if __name__ == "__main__":
    main()
