#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261205 submission.

The front page is rendered ahead of time by generate.py and stored as
frontpage.png next to this file. Running this program publishes that
image as /output/entry.png. Standard library only, no network access,
and the same input always produces the same output bytes.
"""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
TARGET_DIR = Path("/output")
TARGET_FILE = TARGET_DIR / "entry.png"


def publish() -> None:
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "frontpage.png", TARGET_FILE)


if __name__ == "__main__":
    publish()
