#!/usr/bin/env python3
"""WORLD PULSE entrypoint (Python 3.13, standard library only).

The entry image is the entry.png beside this file, drawn offline by
src/build.py from research/world_news_2026-12-05.json; this program copies it
to /output/entry.png. The gate takes a whole PNG or JPEG of at most 1 MiB and
1024 by 1024 pixels, and the judge sees exactly the bytes copied.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """A PNG's or JPEG's width and height from its first bytes, or None."""
    with open(path, "rb") as fh:
        head = fh.read(min(os.path.getsize(path), 4 * 1024 * 1024))
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 24 and head[:8] == png_sig and head[12:16] == b"IHDR":
        w, h = struct.unpack(">II", head[16:24])
        return w, h
    if len(head) < 3 or head[0] != 0xFF or head[1] != 0xD8 or head[2] != 0xFF:
        return None
    at = 2
    while at + 9 <= len(head) and head[at] == 0xFF:
        m = head[at + 1]
        if m == 0xFF:
            at += 1
        elif m == 0x01 or 0xD0 <= m <= 0xD8:
            at += 2
        elif 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            h, w = struct.unpack(">HH", head[at + 5:at + 9])
            return w, h
        elif m == 0xD9 or m == 0xDA:
            return None
        else:
            at += 2 + struct.unpack(">H", head[at + 2:at + 4])[0]
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)

    size = os.path.getsize(src)
    dims = picture_size(src)
    problems = []
    if size > MAX_BYTES:
        problems.append("picture cap: entry.png is %d bytes (max %d)" % (size, MAX_BYTES))
    if dims is None:
        problems.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append("picture cap: entry.png is %dx%d pixels (max %dx%d)"
                        % (dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT))
    if problems:
        facts = "%d bytes" % size if dims is None else "%d bytes, %dx%d pixels" % (size, dims[0], dims[1])
        print("main.py: copied entry.png (%s), but the gate refuses it (%d reason%s):"
              % (facts, len(problems), "s" if len(problems) != 1 else ""), file=sys.stderr)
        for p in problems:
            print("  " + p, file=sys.stderr)
        return 1
    print("main.py: copied entry.png (%d bytes, %dx%d pixels)" % (size, dims[0], dims[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
