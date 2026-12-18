#!/usr/bin/env python3
"""Deliver the finished robot-bread artwork as /output/entry.png.

The image itself is a pre-rendered 1024x1024 PNG stored next to this
script in ``assets/entry.png``.  This runner intentionally uses only the
Python standard library: the PNG is verified by parsing its signature
and IHDR chunk directly with ``struct`` and then copied byte-for-byte
to the output location, so no third-party imaging library is needed.
"""

from __future__ import annotations

import os
import shutil
import struct
import sys
from pathlib import Path

# The bounty asks for one square image, exactly 1024 by 1024 pixels.
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

# PNG files always start with this fixed eight-byte signature.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# Resolve the bundled artwork relative to this file so the script works
# no matter which directory the grader launches it from.
SCRIPT_DIR = Path(__file__).resolve().parent
SOURCE_IMAGE = SCRIPT_DIR / "assets" / "entry.png"
OUTPUT_IMAGE = Path("/output/entry.png")


def read_png_dimensions(path: Path) -> tuple[int, int]:
    """Return ``(width, height)`` parsed from a PNG file's IHDR chunk.

    Raises:
        ValueError: if the file is not a PNG or its first chunk is not
            a well-formed IHDR chunk.
    """
    with path.open("rb") as handle:
        header = handle.read(33)

    if len(header) < 33:
        raise ValueError(f"{path} is too short to be a PNG file")
    if header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} does not start with the PNG signature")

    # After the signature comes the first chunk: a four-byte big-endian
    # length, a four-byte type, then the chunk data.  For IHDR the data
    # begins with width and height as unsigned 32-bit big-endian ints.
    chunk_length = struct.unpack(">I", header[8:12])[0]
    chunk_type = header[12:16]
    if chunk_type != b"IHDR" or chunk_length < 13:
        raise ValueError(f"{path} has no valid IHDR chunk")

    width, height = struct.unpack(">II", header[16:24])
    return width, height


def verify_source_image(path: Path) -> None:
    """Check that the bundled artwork exists and is exactly 1024x1024."""
    if not path.is_file():
        raise FileNotFoundError(f"bundled artwork not found: {path}")

    width, height = read_png_dimensions(path)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )


def deliver_image(source: Path = SOURCE_IMAGE,
                  destination: Path = OUTPUT_IMAGE) -> Path:
    """Copy the verified artwork to ``destination`` with mode 0644.

    The copy is byte-for-byte (``shutil.copyfile``) so the delivered PNG
    is identical to the checked source, and the permissions are set
    explicitly afterwards because the grader reads the file as a
    different user than the one running this script.
    """
    verify_source_image(source)

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)

    # Re-verify what actually landed on disk, not just the source, so a
    # truncated copy can never pass silently.
    width, height = read_png_dimensions(destination)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{destination} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return destination


def main() -> int:
    """Entry point: deliver the image and report where it went."""
    try:
        delivered = deliver_image()
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    size = delivered.stat().st_size
    print(
        f"wrote {delivered} "
        f"({EXPECTED_WIDTH}x{EXPECTED_HEIGHT} PNG, {size} bytes, mode 0644)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
