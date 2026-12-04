#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

Deterministic and offline: it only copies the bundled entry.png that
sits next to this file. No network access, no randomness, so two runs
write identical bytes.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main() -> None:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"wrote {DST} sha256={digest}")


if __name__ == "__main__":
    sys.exit(main())
