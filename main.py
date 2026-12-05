#!/usr/bin/env python3
"""Sunday News in One Image - 6 December 2026.

Entrypoint for the make.fun competition
u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.

The front page image was produced ahead of time by render.py (Pillow,
used only as a local build tool) and is committed to this repository as
entry.png. This program relies solely on the standard library: it copies
those bytes unchanged into the output directory and checks the PNG header
and dimensions with struct, so it works inside the grader's sandbox, which
has no third-party packages available.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py

The output directory defaults to "out" when MAKEFUN_OUTPUT_DIR is unset.
Every grader run therefore writes identical bytes: the image is copied
byte for byte and never modified, guaranteeing a deterministic output.

The output directory itself is never removed, only its contents are
cleared before writing, because the grader may mount it as a volume.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def verify_png(data):
    """Check the PNG signature and IHDR dimensions; raise on mismatch."""
    if len(data) < 33:
        raise ValueError("entry.png is too short to be a PNG file")
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png does not start with the PNG signature")
    length, chunk_type = struct.unpack(">I4s", data[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("entry.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    if len(data) > MAX_BYTES:
        raise ValueError(
            "entry.png is %d bytes, over the 1 MiB limit" % len(data)
        )


def clean_contents(out_dir):
    """Remove only the contents of the output directory, never the dir."""
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for inner in os.listdir(path):
                os.remove(os.path.join(path, inner))
            os.rmdir(path)
        else:
            os.remove(path)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    verify_png(data)
    os.makedirs(out_dir, exist_ok=True)
    clean_contents(out_dir)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(data)
    print("wrote %s (%d bytes)" % (out_path, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
