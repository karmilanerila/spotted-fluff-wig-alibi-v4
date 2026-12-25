#!/usr/bin/env python3
"""The Spotted Fluff Wig Alibi.

A white dog with black spots, wearing a wig of torn pillow fluff,
side-eyeing the camera with one paw still on the ripped cushion --
pretending it never touched a thing. The fluff wig is the alibi;
the paw on the cushion is the confession.

Copies the bundled picture (entry.jpg, 1024x1024 JPEG) to
$MAKEFUN_OUTPUT_DIR/entry.png as the kit requires.
"""
import hashlib
import os
import shutil
from pathlib import Path

EXPECTED_SHA256 = "10f6fe5f45119827efee815fa733b8be79f8aecb4ae040fc4de3e8e73b022783"
EXPECTED_BYTES = 297285
GATE_MAX_BYTES = 1024 * 1024  # kit gate: at most 1 MiB, at most 1024x1024


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.jpg"
    data = src.read_bytes()
    # Verify the bundled picture is exactly the QC-passed frame before
    # writing it out: whole JPEG, expected size and hash, inside the gate.
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", "not a whole JPEG"
    assert len(data) == EXPECTED_BYTES <= GATE_MAX_BYTES, "size outside gate"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "hash mismatch"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    # Byte-identical output: the judged frame is the bundled frame.
    assert dst.read_bytes() == data, "output differs from bundled picture"


if __name__ == "__main__":
    main()
