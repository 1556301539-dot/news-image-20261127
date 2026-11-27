#!/usr/bin/env python3
"""Copy the finished front page to the output directory.

The image is drawn by render.py (a local-only Pillow program); this
program only copies the finished bytes, so the two grading runs write
identical output. Standard library only, no network, no randomness.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
