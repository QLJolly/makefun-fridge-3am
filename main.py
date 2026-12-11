"""One Image: The Fridge at 3 A.M. — make.fun entry.

The program ships the finished image as fridge.png (a 1024x1024 PNG drawn
during the build: takeout boxes holding a hushed midnight meeting under the
fridge bulb, a milk carton standing guard, a slice of cake peeking out) and
writes it to /output/entry.png. One frame, one joke, no text.

Everything is deterministic: the same input file always produces the same
output bytes. Python 3.13 standard library only.
"""

import os
import struct
import sys

SOURCE_NAME = "fridge.png"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"
MAX_BYTES = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate(data):
    """Check the image is the PNG this entry ships, at the required size."""
    if len(data) > MAX_BYTES:
        raise ValueError("image is %d bytes, over the 1 MiB cap" % len(data))
    if len(data) < 1000:
        raise ValueError("image is only %d bytes, too small to be the entry" % len(data))
    if data[:8] != PNG_MAGIC:
        raise ValueError("fridge.png is not a PNG file")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError("image is %dx%d, expected 1024x1024" % (width, height))
    if data[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        raise ValueError("PNG is truncated: no IEND trailer")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, SOURCE_NAME), "rb") as handle:
        data = handle.read()
    validate(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(out_path, "wb") as handle:
        handle.write(data)
    print("wrote %s (%d bytes, 1024x1024 PNG)" % (out_path, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
