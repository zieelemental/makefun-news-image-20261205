#!/usr/bin/env python3
"""Copy entry.png to the output directory.

Respects MAKEFUN_OUTPUT_DIR when set, otherwise writes to /output/entry.png.
Standard library only, no network, deterministic: every run writes the
same bytes.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
