#!/usr/bin/env python3
"""make.fun entrypoint: copy entry.png to /output/entry.png.

Standard library only, no network. The image is the v19 magazine
render of the 29 Nov 2026 news image (1024x1024, under 1 MiB).
All 25 stories are pure 29 Nov 2026 events, each labelled with its
date and source on the image.
Running this twice, from any directory, writes byte-identical output.
"""
import pathlib
import shutil

HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("/output/entry.png")


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", OUT)


if __name__ == "__main__":
    main()
