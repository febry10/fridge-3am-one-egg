#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. — entry program.

The artwork (entry.png, shipped in this repository) tells one story:
while the other eggs sleep in their carton bunk beds under the fridge
bulb at 3 a.m., one egg tiptoes away with a tiny suitcase and scarf.

This program validates the shipped PNG (signature, IHDR dimensions,
1 MiB cap) and copies it byte for byte to /output/entry.png, plus
$MAKEFUN_OUTPUT_DIR/entry.png when that variable is set. Standard
library only, no network.
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB
EXPECTED = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def fail(message):
    raise SystemExit(f"entry.png check failed: {message}")


def validate(data):
    if len(data) > MAX_BYTES:
        fail(f"{len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        fail("missing PNG signature")
    # First chunk must be IHDR: length(4) type(4) width(4) height(4)
    if len(data) < 8 + 8 + 13 or data[12:16] != b"IHDR":
        fail("first chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED:
        fail(f"is {width}x{height}, expected {EXPECTED[0]}x{EXPECTED[1]}")
    if not data.rstrip().endswith(b"IEND\xaeB`\x82"):
        fail("does not end with a complete IEND chunk")
    return width, height


def main():
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    width, height = validate(data)
    digest = hashlib.sha256(data).hexdigest()

    destinations = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir and env_dir not in destinations:
        destinations.append(env_dir)

    written = []
    for out_dir in destinations:
        try:
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "entry.png")
            shutil.copyfile(SOURCE, out_path)
            # Read the copy back and re-validate it as a whole PNG, so a
            # truncated write can never pass as a finished entry.
            with open(out_path, "rb") as fh:
                copied = fh.read()
            validate(copied)
            if hashlib.sha256(copied).hexdigest() != digest:
                fail(f"copy at {out_path} does not match the source")
            written.append(out_path)
        except OSError as exc:
            if out_dir == "/output" and env_dir:
                continue  # local run without /output; env dir is the target
            raise SystemExit(f"cannot write to {out_dir}: {exc}") from exc

    if not written:
        fail("no output directory was writable")
    print(
        f"wrote {', '.join(written)} "
        f"({width}x{height}, {len(data)} bytes, sha256 {digest})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
