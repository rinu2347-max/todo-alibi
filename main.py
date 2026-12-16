#!/usr/bin/env python3
"""The 2024 TODO Alibi: one line defending an ancient TODO comment."""

import os
from pathlib import Path

ALIBI = (
    "That TODO from 2024 isn't unfinished work; it's a load-bearing "
    "comment, and removing it would collapse the whole file's morale."
)


def main() -> None:
    """Print the alibi and save it where the grader looks for it."""
    print(ALIBI)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ALIBI + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
