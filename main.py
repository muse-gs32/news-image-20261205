#!/usr/bin/env python3
"""Entry point: copy the committed front-page image to /output/entry.png.

The image (news.png, 1024x1024) is drawn offline by build_image.py from
verified Dec 5, 2026 news. Copying fixed bytes keeps both sandbox runs
identical and needs no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "news.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
