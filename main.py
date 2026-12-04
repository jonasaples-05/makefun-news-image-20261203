#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

Deterministic and offline: it validates the bundled entry.png that
sits next to this file (PNG format, 1024x1024, under the 1 MiB limit)
and copies it. No network access, no randomness, so two runs write
identical bytes.
"""
import argparse
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def validate_png(path: str) -> int:
    """Check the bundled image is a 1024x1024 PNG under the 1 MiB limit.

    Returns the file size in bytes. Exits with a clear message when
    the file is missing, is not a PNG, has the wrong dimensions, or
    is too large.
    """
    if not os.path.isfile(path):
        raise SystemExit(f"missing entry image: {path}")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry image too large: {size} bytes (limit {MAX_BYTES})")
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != PNG_MAGIC or header[12:16] != b"IHDR":
        raise SystemExit("entry image is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(f"entry image is {width}x{height}, expected 1024x1024")
    return size


def sha256_of(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=DST,
                        help="where to write the entry image (default: %(default)s)")
    parser.add_argument("--verify-only", action="store_true",
                        help="only check the existing output matches the source, do not rewrite it")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    size = validate_png(SRC)
    if args.verify_only:
        if not os.path.isfile(args.output):
            raise SystemExit(f"no output to verify: {args.output}")
        if sha256_of(args.output) != sha256_of(SRC):
            raise SystemExit(f"output does not match source: {args.output}")
        print(f"verified {args.output} sha256={sha256_of(SRC)} ({size} bytes)")
        return
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    shutil.copyfile(SRC, args.output)
    if sha256_of(args.output) != sha256_of(SRC):
        raise SystemExit(f"copy failed: {args.output} differs from source")
    print(f"wrote {args.output} sha256={sha256_of(SRC)} ({size} bytes)")


if __name__ == "__main__":
    sys.exit(main())
