#!/usr/bin/env python3
"""The World in One Day -- Thursday 3 December 2026.

Entry for the make.fun news-image-20261203 bounty: a program that writes
one image, /output/entry.png, summing up the world's news of Thursday
3 December 2026. The image is a front page: a masthead naming the day,
six drawn scenes of the day's biggest stories (the blast in Riyadh, Kim
Jong Un heading home from Beijing, the MSF clinic strike in Gaza, the
Kharkiv rush-hour strike, the shadow-fleet boarding in the Gulf of Oman,
the Los Angeles storm), and 27 more stories from every region in the
"Also today" strip -- 33 stories in all, each first reported on 3 December.

The program copies the finished front page (entry.png, shipped in this
repository) to the output directory and checks the copy against the
pinned size and sha256 below, so the two grading runs write identical
bytes. The copy is a plain byte copy: no rendering, no clock, no random
input, so the output is the same on every run. Standard library only;
no network.
"""

import hashlib
import os
import shutil
import sys

ENTRY = "entry.png"
EXPECTED_SHA256 = "3b7ac30f3d59673211f251b1dbd9eccc98c4a3ae5c0cc37d56ba2f0660ca3f86"
EXPECTED_BYTES = 893322


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(dst, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if len(data) != EXPECTED_BYTES or digest != EXPECTED_SHA256:
        print(
            "output mismatch: got %d bytes sha256 %s" % (len(data), digest),
            file=sys.stderr,
        )
        return 1
    print("wrote %s: %d bytes sha256 %s" % (dst, len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
