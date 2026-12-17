#!/usr/bin/env python3
"""Write the entry picture to /output/entry.png.

A tiny, earnest kitchen robot dusted in flour proudly holds a hilariously
lopsided sourdough loaf. The artwork is generated at build time and shipped
as an in-repository asset; this program simply and deterministically places
it at the path the competition's scorer reads.
"""

import os
import shutil
from pathlib import Path

ASSET = "robot_bread.png"
OUTPUT_NAME = "entry.png"
MAX_BYTES = 1048576  # the scorer's 1 MiB gate
EXPECTED_SIZE = (1024, 1024)


def output_dir() -> Path:
    """Resolve the directory the harness asks us to write into."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Copy the committed artwork into the output directory, unchanged."""
    here = Path(__file__).resolve().parent
    source = here / ASSET
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / OUTPUT_NAME
    shutil.copyfile(source, target)

    # Fail loudly rather than hand the judge an image the gate would reject.
    if target.stat().st_size > MAX_BYTES:
        raise ValueError("entry image exceeds the 1 MiB size gate")


if __name__ == "__main__":
    main()
