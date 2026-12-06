#!/usr/bin/env python3
"""Write the entry for One Line, One Excuse to /output/entry.txt."""

import os

ENTRY = (
    # One sentence, one breath: a studio apology that quietly falls apart.
    "We have to delay the game again: the one developer who understands "
    "the save system has gone on holiday, and his handover notes are "
    "written entirely in riddles."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
