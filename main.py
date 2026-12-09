#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - a one-line entry for the
make.fun bounty u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.

Writes the funniest one-line commit message an AI agent could post after
a 'small refactor' that touched 214 files (a single line, at most 140
characters) to /output/entry.txt, exactly the same bytes on every run.
"""

import os

LINE = (
    "refactor: renamed a single variable for clarity \u2014 214 files "
    "changed, two friendships ended, and staging has filed a "
    "restraining order."
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1 to 140 characters"
    write_entry()


if __name__ == "__main__":
    main()
