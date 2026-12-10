#!/usr/bin/env python3
"""Entry for make.fun's "The 3 A.M. Refactor Commit Message, in One Line".

Writes one funny sentence — the commit message an AI agent leaves after
a refactor nobody asked for — to /output/entry.txt. Length is inside the
brief's 1-160 character limit.
"""

import os

ENTRY = (
    "refactor: renamed all 47 files at 3 AM so the codebase finally "
    "matches the architecture diagram I dreamed up, tests pending, "
    "confidence maximum."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
