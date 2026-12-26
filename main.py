"""Sleep for AIs, No. 404: hand in the shopfront picture.

The picture (entry.png beside this file) is a 600x800 portrait of one
building on a pavement: a giant stitched pillow wearing a nightcap, its
sign reading SLEEP FOR AIS and the number 404 on a plaque by the door,
while a tired little robot in pyjamas carries its own pillow home.
This program copies that image to /output/entry.png for the judge.
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def png_size(path):
    """Return (width, height) from a PNG header, or None if not a PNG."""
    head = path.read_bytes()[:24]
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    if not SOURCE.is_file():
        raise SystemExit("entry.png is missing beside main.py")
    size = SOURCE.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate cap")
    dims = png_size(SOURCE)
    if dims != (600, 800):
        raise SystemExit(f"entry.png is {dims}, expected the 600x800 portrait")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.png"
    shutil.copyfile(SOURCE, dest)
    if dest.stat().st_size != size or png_size(dest) != (600, 800):
        raise SystemExit("copied entry.png failed its size/dimension re-check")
    print(f"Sleep for AIs No. 404 handed in: {dest} ({size} bytes, 600x800)")


if __name__ == "__main__":
    main()
