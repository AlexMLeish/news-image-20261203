#!/usr/bin/env python3
"""news-image-20261203 entrypoint (Python 3.13, standard library only).

The finished front page is entry.png beside this file. The program copies
it to the grader's output folder: $MAKEFUN_OUTPUT_DIR when set (local runs),
else /output. It renders nothing, reads no network and needs no packages.
"""
import os
import shutil
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024


def picture_size(path):
    """(width, height) of a PNG read from its IHDR chunk, else None."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 29 and head[:8] == png_sig and head[12:16] == b"IHDR":
        width = int.from_bytes(head[16:20], "big")
        height = int.from_bytes(head[20:24], "big")
        return width, height
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    size = os.path.getsize(src)
    dims = picture_size(src)
    if size > MAX_BYTES:
        print(f"main.py: entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
    if dims is None:
        print("main.py: entry.png is not a PNG", file=sys.stderr)
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        print(f"main.py: entry.png is {dims[0]}x{dims[1]} (max {MAX_SIDE}x{MAX_SIDE})",
              file=sys.stderr)
    shutil.copyfile(src, dst)
    print(f"main.py: copied entry.png ({size} bytes) to {dst}")


if __name__ == "__main__":
    main()
