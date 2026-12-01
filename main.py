#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam — entry program.

Copies the pre-made artwork entry.png to /output/entry.png.
No network, no extra dependencies.
"""
import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    # Validate the source is a real PNG before copying.
    with open(SRC, "rb") as f:
        header = f.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        print("error: entry.png is not a valid PNG (bad signature)", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Verify the copy is byte-for-byte the same size as the source.
    src_size = os.path.getsize(SRC)
    dst_size = os.path.getsize(dst)
    if dst_size != src_size:
        print(f"error: copied size {dst_size} != source size {src_size}", file=sys.stderr)
        sys.exit(1)
    print(f"wrote {dst} ({dst_size} bytes)")


if __name__ == "__main__":
    main()
