# news-image-20261126 entry (Python 3.13, standard library only).
#
# The entry image is entry.png in this directory: a newspaper-style
# infographic summing up the world's news of Thursday 26 November 2026
# (the EU summit in Brussels ending with no deal on the 2028-2034 budget
# or a $49bn loan for Ukraine, US tariffs on 14 trading partners, the
# drone attack in Kuwait that killed 2 Italians, the Cairo tanker blast
# that killed 31, Ebola in Congo passing 12,000 cases, plus four more
# stories in the bottom strip). This program copies those exact bytes to
# /output/entry.png, so two runs always write the same file. No network,
# no third-party code.
#
# Run it outside the grader's container with:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import hashlib
import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
OUTPUT_LIMIT_BYTES = 1_048_576


def sha256_of(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(1 << 16)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"error: entry image missing: {src}", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    if dst.stat().st_size != src.stat().st_size:
        print("error: copied size differs from source", file=sys.stderr)
        return 1
    if sha256_of(dst) != sha256_of(src):
        print("error: copied bytes differ from source", file=sys.stderr)
        return 1
    if dst.stat().st_size > OUTPUT_LIMIT_BYTES:
        print(f"error: output is {dst.stat().st_size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    with dst.open("rb") as fh:
        if fh.read(8) != PNG_MAGIC:
            print("error: output is not a PNG file", file=sys.stderr)
            return 1
    print(f"wrote {dst} ({dst.stat().st_size} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
