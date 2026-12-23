#!/usr/bin/env python3
"""The Shadow Did It.

One square picture for the make.fun bounty "The Cat Clearly Did Not
Knock Over That Mug": an orange tabby sits primly beside a toppled
red mug and a glossy coffee spill, eyes enormous and innocent --
while its own shadow on the wall behind re-enacts the crime, paw
stretched out tipping the mug over.

The artwork was rendered at build time and is committed beside this
script as entry-art.jpg (1024x1024). This program is stdlib-only:
it copies those bytes to /output/entry.png, which the gate accepts
as a whole JPEG image.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "entry-art.jpg")


def output_path():
    # The harness mounts /output; fall back to a local folder so the
    # program also runs on a plain checkout.
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.png"
    local = os.path.join(HERE, "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.png")


def check_artwork(path):
    """Refuse to ship anything the gate would reject outright."""
    size = os.path.getsize(path)
    if size == 0 or size > 1024 * 1024:
        raise ValueError(f"artwork is {size} bytes, gate allows at most 1 MiB")
    with open(path, "rb") as fh:
        head = fh.read(3)
    if head[:2] != b"\xff\xd8":  # JPEG start-of-image marker
        raise ValueError("artwork is not a JPEG")


def main():
    if not os.path.isfile(ART):
        print(f"missing artwork: {ART}", file=sys.stderr)
        return 1
    check_artwork(ART)
    dest = output_path()
    shutil.copyfile(ART, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
