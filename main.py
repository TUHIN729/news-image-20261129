"""One Day on Earth — news-image-20261129.

Copies the pre-built front-page image (entry.png, which sits beside
this program) to the output directory as entry.png.

Deterministic: no network, no randomness, no environment secrets.
The output bytes are exactly the bytes of entry.png.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    # Guard against a truncated copy: the output must be byte-identical
    # to the image held in this repository.
    if os.path.getsize(dest) != os.path.getsize(source):
        raise RuntimeError("entry.png copy is incomplete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
