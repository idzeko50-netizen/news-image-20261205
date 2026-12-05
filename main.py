#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261205.

Copies the pre-drawn front page (entry/entry.png, made by compose.py)
to MAKEFUN_OUTPUT_DIR (default /output), then verifies the copy:
PNG magic, IHDR chunk with 1024x1024 dimensions, size under 1 MiB,
SHA-256 identical to the source, and file mode 0644.
Standard library only; no network."""

import hashlib
import os
import stat
import sys

MAX_BYTES = 1048576
EXPECTED_W, EXPECTED_H = 1024, 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_png_header(path):
    """Return (width, height) from the IHDR chunk, checking PNG magic."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: bad magic bytes")
    if head[12:16] != b"IHDR":
        raise ValueError("not a PNG file: first chunk is not IHDR")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def check_png_tail(path):
    """A whole PNG ends with the 12-byte IEND chunk."""
    with open(path, "rb") as fh:
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    if len(tail) != 12 or tail[4:8] != b"IEND":
        raise ValueError("not a whole PNG file: missing IEND chunk")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry", "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    # Verify the source image before copying anything.
    src_w, src_h = read_png_header(src)
    if (src_w, src_h) != (EXPECTED_W, EXPECTED_H):
        raise ValueError("source is %dx%d, expected %dx%d" % (
            src_w, src_h, EXPECTED_W, EXPECTED_H))
    src_size = os.path.getsize(src)
    if src_size > MAX_BYTES:
        raise ValueError("source is %d bytes, over the 1 MiB limit"
                         % src_size)
    src_hash = sha256_of(src)

    with open(src, "rb") as fin, open(dst, "wb") as fout:
        while True:
            chunk = fin.read(65536)
            if not chunk:
                break
            fout.write(chunk)
    os.chmod(dst, 0o644)

    # Verify the copy: magic, dimensions, size, hash, mode, IEND tail.
    dst_w, dst_h = read_png_header(dst)
    check_png_tail(dst)
    if (dst_w, dst_h) != (EXPECTED_W, EXPECTED_H):
        raise ValueError("output is %dx%d, expected %dx%d" % (
            dst_w, dst_h, EXPECTED_W, EXPECTED_H))
    dst_size = os.path.getsize(dst)
    if dst_size != src_size:
        raise ValueError("output size %d != source size %d"
                         % (dst_size, src_size))
    dst_hash = sha256_of(dst)
    if dst_hash != src_hash:
        raise ValueError("output SHA-256 %s != source %s"
                         % (dst_hash, src_hash))
    mode = stat.S_IMODE(os.stat(dst).st_mode)
    if mode != 0o644:
        raise ValueError("output mode is %o, expected 644" % mode)

    print("wrote %s (%d bytes, %dx%d, sha256=%s)"
          % (dst, dst_size, dst_w, dst_h, dst_hash))
    return 0


if __name__ == "__main__":
    sys.exit(main())
