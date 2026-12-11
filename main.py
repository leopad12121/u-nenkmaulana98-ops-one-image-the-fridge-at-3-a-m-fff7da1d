#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. entry (program/v1).

Writes the entry picture to /output/entry.png: a stick of butter sunbathing
on a cracker deckchair under the fridge light bulb, sunglasses on, olive
cocktail in hand, blissfully melting — while the ice cube beside it panics.
Ten gag concepts were scored against the brief (see CANDIDATES.md), the top
three were AI-generated, the butter won, and it was revised once with a
tighter crop so the joke fills the thumbnail.

Stdlib only, no network, fully deterministic: the same bytes every run.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "fridge.png")

MAX_BYTES = 1048576  # the bounty gate: /output/entry.png at most 1 MiB
MAX_SIDE = 1024      # ... and at most 1024 by 1024 pixels


def check_png(path):
    """Gate self-check, stdlib only: whole PNG, size and dimensions in limits."""
    with open(path, "rb") as f:
        head = f.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    assert len(head) >= 33 and head[12:16] == b"IHDR", "no IHDR"
    width, height = struct.unpack(">II", head[16:24])
    assert width <= MAX_SIDE and height <= MAX_SIDE, "too large: %dx%d" % (width, height)
    assert os.path.getsize(path) <= MAX_BYTES, "over 1 MiB"
    return width, height


def main():
    assert os.path.isfile(SRC), "missing shipped picture: fridge.png"
    outdir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(outdir, exist_ok=True)
    os.chmod(outdir, 0o755)
    dest = os.path.join(outdir, "entry.png")
    shutil.copyfile(SRC, dest)
    os.chmod(dest, 0o644)
    width, height = check_png(dest)
    print("wrote", dest, os.path.getsize(dest), "bytes, %dx%d, gate OK" % (width, height))


if __name__ == "__main__":
    main()
