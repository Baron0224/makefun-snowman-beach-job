#!/usr/bin/env python3
"""Snowman on His First Beach Job: The Melting
Ice Cream Seller (v1).

Gate: program writes /output/entry.png, a
whole PNG, 1024x1024, at most 1 MiB
(1,048,576 bytes).

Judge criteria, in order:
1. Shows a snowman on his first day at a
   beach job, or an ice cream seller in full
   summer sun bravely pretending he is not
   melting; off-subject loses to any
   on-subject picture.
2. The joke lands at a glance: the first-day
   beach shift or the brave pretense of not
   melting is funny in one look, with no
   caption or hint needed.
3. The face and pose are full of charm, with
   an expression and body language that make
   the snowman or seller easy to love.
4. The craft is strong: clear composition,
   confident shapes, rich colour and light,
   a finished, appealing look.
5. Family-friendly, no brand logos, no known
   cartoon or film characters.

Design: both readings in one figure - a
snowman who IS the ice cream seller, on his
first beach shift. He stands behind his cart
in a striped apron and paper hat, proudly
holding up one perfect cone with a brave,
rosy-cheeked grin (criteria 1, 3), while
melt-drips run down his face and arms, his
stick arm droops over the cart edge dripping,
and a puddle spreads at his base under a
blazing sun (2). The pretense is the joke:
maximum melting, total professional pride.
A seagull perched on the cart eyes the cone,
adding a second glance of comedy without
stealing the subject (2, 4). Bright beach
dressing - umbrellas, sea, sailboat, crab,
sandcastle - keeps it family-friendly and
finished (4, 5). No text or logos anywhere:
pose, drips and puddle carry the gag (2, 5).

The prepared 1024x1024 entry.png ships in
this repository; this program verifies it
(PNG signature, dimensions, size cap) and
copies it to /output/entry.png, then verifies
the written bytes match.
"""
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "entry.png")
OUTPUT_PATH = (
    "/output/entry.png"
    if os.path.isdir("/output")
    else os.path.join("output", "entry.png")
)
MAX_BYTES = 1_048_576


def check_png(data, where):
    assert data[:8] == b"\x89PNG\r\n\x1a\n", (
        f"{where}: not a PNG"
    )
    assert len(data) <= MAX_BYTES, (
        f"{where}: {len(data)} bytes over cap"
    )
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (1024, 1024), (
        f"{where}: {width}x{height}"
    )
    # IHDR first, IEND last (gate: whole PNG, not truncated):
    assert data[12:16] == b"IHDR", f"{where}: no IHDR"
    assert data[-8:-4] == b"IEND", f"{where}: truncated PNG"
    # IHDR payload: bit depth and colour type must be a
    # real image layout (palette or RGB), never a stub:
    bit_depth, colour_type = data[24], data[25]
    assert bit_depth in (1, 2, 4, 8, 16), (
        f"{where}: bit depth {bit_depth}"
    )
    assert colour_type in (0, 2, 3, 4, 6), (
        f"{where}: colour type {colour_type}"
    )


def main():
    with open(SOURCE_PATH, "rb") as fh:
        data = fh.read()
    check_png(data, "source entry.png")
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(data)
    try:
        os.chmod(tmp_path, 0o644)
    except OSError:
        pass
    os.replace(tmp_path, OUTPUT_PATH)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    assert written == data, (
        "written /output/entry.png differs "
        "from the prepared image"
    )
    check_png(written, "/output/entry.png")
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
