#!/usr/bin/env python3
"""Deterministic entry: instant noodles review their owner's life choices, Yelp-style."""

import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ Third packet this week, boiled at 2 a.m. in yesterday's unwashed "
    "mug because the assignment's due at nine — I'm not dinner, I'm a cry "
    "for help with seasoning."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
