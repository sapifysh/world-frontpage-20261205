#!/usr/bin/env python3
"""Entry program: writes the entry image to /output/entry.png.
Standard library only, no network, deterministic."""
import os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "frontpage.png"), "/output/entry.png")

if __name__ == "__main__":
    main()
