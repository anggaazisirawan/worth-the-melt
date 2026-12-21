"""Worth the melt: one snowman, one queue, one hot coffee.

scene.jpg beside this file is the whole joke at 1024 by 1024:
he has taken a ticket, joined the line like everyone else, and
is quietly puddling on the cafe floor while his cup steams on
the counter. This program hands that picture to the judge.
"""

import os
import shutil
from pathlib import Path

PICTURE = Path(__file__).resolve().parent / "scene.jpg"
BYTE_CAP = 1_048_576


def place_picture():
    payload = PICTURE.read_bytes()
    if len(payload) > BYTE_CAP:
        raise ValueError(f"scene.jpg is {len(payload)} bytes, over {BYTE_CAP}")
    if payload[:2] != b"\xff\xd8":
        raise ValueError("scene.jpg does not start like a JPEG")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    filed = destination / "entry.png"
    shutil.copyfile(PICTURE, filed)
    if filed.read_bytes() != payload:
        raise RuntimeError("the filed picture differs from scene.jpg")
    return filed, len(payload)


if __name__ == "__main__":
    filed, size = place_picture()
    print(f"queued and filed: {filed.name}, {size} bytes, still melting")
