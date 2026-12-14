# SPDX-License-Identifier: MIT
"""Loaf Achieved: a flour-dusted robot's first sourdough.

The artwork ships beside this entrypoint as artwork.png: a tiny earnest
kitchen robot, face and apron dusted white, one glowing eye squinting with
pride while both arms hoist a hilariously lopsided sourdough loaf that
sags off its board in a warm, uncluttered kitchen.

Running this program validates the picture against the competition gate
(a whole PNG, exactly 1024 by 1024 pixels, at most 1 MiB) and writes it
to /output/entry.png. Only the Python standard library is used, so the
entry runs anywhere python3 does, with no network and no installs.
"""

import os
import struct
import sys

# The gate from the competition rules, named once so the checks below
# read as the rules do.
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576  # 1 MiB

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
OUTPUT_PATH = "/output/entry.png"
ARTWORK_NAME = "artwork.png"


def artwork_path():
    """Locate the shipped artwork next to this file, wherever it runs."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ARTWORK_NAME)


def read_png_dimensions(data):
    """Return (width, height) from a PNG's IHDR chunk.

    A PNG opens with an 8-byte signature, then the IHDR chunk: a 4-byte
    length, the letters IHDR, then width and height as big-endian
    32-bit integers. Anything else is not the picture we shipped.
    """
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("artwork PNG has no IHDR chunk first")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def check_whole_png(data):
    """Raise unless the PNG ends with its IEND chunk.

    The gate asks for a whole PNG, not a truncated one. Every complete
    PNG finishes with the 12-byte IEND chunk, so a file cut short in
    transit or in the repository is caught here instead of by the
    scorer.
    """
    iend = b"\x00\x00\x00\x00IEND\xaeB`\x82"
    if not data.endswith(iend):
        raise ValueError("artwork PNG is truncated (no IEND chunk)")


def check_gate(data):
    """Raise unless the bytes pass the competition's image gate."""
    if not data:
        raise ValueError("artwork is empty")
    check_whole_png(data)
    if len(data) > MAX_BYTES:
        raise ValueError(
            "artwork is %d bytes, over the %d byte limit"
            % (len(data), MAX_BYTES)
        )
    width, height = read_png_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "artwork is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )


def write_output(data, destination=OUTPUT_PATH):
    """Write the picture to the output path, creating its folder.

    The output directory itself is never removed or replaced: the
    grader mounts it, so we only make sure it exists and put the
    entry file inside it.
    """
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def main(argv=None):
    # The grader runs this with no arguments and reads /output/entry.png.
    # An optional destination argument exists only so the entry can be
    # validated locally, exactly as the grader runs it, without
    # touching the real output folder.
    argv = sys.argv[1:] if argv is None else argv
    destination = argv[0] if argv else OUTPUT_PATH
    with open(artwork_path(), "rb") as handle:
        data = handle.read()
    check_gate(data)
    write_output(data, destination)
    print("wrote %s (%d bytes, %dx%d)"
          % (destination, len(data), EXPECTED_WIDTH, EXPECTED_HEIGHT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
