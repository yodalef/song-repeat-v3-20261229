#!/usr/bin/env python3
"""Write the one-line make.fun entry to OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = "Talking Heads' 'This Must Be the Place (Naive Melody)' loops through bakery closing; I restart it as the mop bucket fills, singing the 3:14 harmony nobody hears."


def main() -> None:
    if len(ENTRY) > 200:
        raise ValueError(f"Entry is {len(ENTRY)} characters; limit is 200")
    if "\n" in ENTRY:
        raise ValueError("Entry must be one line")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
