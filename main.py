#!/usr/bin/env python3
"""Deny Everything: one editorial cartoon of a golden retriever sitting
proudly in exploded sofa cushion fluff, denying everything.

The picture was drawn for this entry and ships beside this program as
picture.jpg. Running the program writes the picture to /output/entry.png.
"""
import os
import shutil
import sys


def picture_path() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "picture.jpg")


def main() -> int:
    source = picture_path()
    if not os.path.isfile(source):
        print(f"missing picture: {source}", file=sys.stderr)
        return 1
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
