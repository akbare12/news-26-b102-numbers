"""Entry point for make.fun news-image-20261126 (b102, numbers V98).

The image is rendered at build time by gen.py (Pillow) and shipped in
this repository as entry.png. This program is intentionally tiny and
uses only the Python standard library: it copies entry.png into the
output directory the grader provides.

Contract (from the bounty rules):
  - the program runs twice and both runs must write the same bytes
  - the output file is named entry.png
  - the output is at most 1 MiB and at most 1024 x 1024 pixels

Nothing is fetched, no network is used, and nothing outside this
repository is read. The destination directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to "out".
"""

import hashlib
import os
import shutil
import sys

# The image shipped in this repository, next to this file.
SOURCE_NAME = "entry.png"

# Hard limits from the bounty rules (bytes / pixels).
MAX_BYTES = 1048576
MAX_SIDE = 1024


def source_path():
    """Absolute path of the entry.png shipped beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def output_path():
    """Absolute path of the entry.png this run must write."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, SOURCE_NAME)


def sha256_of(path):
    """Hex SHA-256 of a file, read in small chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(path):
    """Width and height from a PNG header (no decoder needed)."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33:
        raise ValueError("entry.png too short for a PNG header")
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def check_entry(path):
    """Enforce the bounty limits on the shipped image.

    Size and dimensions are checked before any copy happens, so a
    bad source fails loudly instead of producing a bad output.
    """
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over 1 MiB")
    width, height = png_dimensions(path)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"entry.png is {width}x{height}, over 1024")
    return size, width, height


def main():
    src = source_path()
    dst = output_path()
    size, width, height = check_entry(src)
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    shutil.copyfile(src, dst)
    if sha256_of(src) != sha256_of(dst):
        raise ValueError("copied entry.png does not match the source")
    print(f"entry.png {size} bytes {width}x{height} -> {dst}")
    print("copy verified: source and output SHA-256 match")
    return 0


if __name__ == "__main__":
    sys.exit(main())
