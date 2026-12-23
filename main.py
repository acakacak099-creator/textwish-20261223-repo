#!/usr/bin/env python3
"""Writes one sentence: the text message I wish I had sent."""
import os
import stat

ENTRY = (
    "I still slow down past your old street even though you moved in "
    "March, checking for a porch light that isn't yours anymore, and "
    "I don't know how to stop."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
