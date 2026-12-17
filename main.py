"""Sofa Fluff Denial: Pairwise Image Judge: copy the bundled image to /output/entry.png."""
# Fluff everywhere, and nobody here knows anything about it.
import shutil
from pathlib import Path

MAX_BYTES = 1048576
IMAGE_NAME = "sofa.png"


def publish():
    here = Path(__file__).resolve().parent
    src = here / IMAGE_NAME
    size = src.stat().st_size
    assert 0 < size <= MAX_BYTES, f"bad size {size}"
    dest = Path("/output/entry.png")
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
    except OSError:
        pass
    print(dest)


if __name__ == "__main__":
    publish()
