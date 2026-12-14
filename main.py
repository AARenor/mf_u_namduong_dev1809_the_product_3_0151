"""Write one studio product-photo prompt for the make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Lay the [PRODUCT] on [SURFACE] by a window. Light only from the window. Shoot at table height, 50mm, f/8. Example: a stapler on white linen, window on the left, camera level with the desk."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
