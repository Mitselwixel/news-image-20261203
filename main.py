#!/usr/bin/env python3
"""Entry program for '3 December 2026 in One Image'.

Copies the pre-rendered entry.png (which sits next to this file in the
repository) into the output directory as entry.png.

Standard library only. No network access. Deterministic: running it twice
produces byte-identical output.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
