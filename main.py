#!/usr/bin/env python3
"""A bathroom-mirror note: day 90 of the defogged half and the scratchy towel.

Writes exactly one line to $OUTPUT_DIR/entry.txt (default /output).
Nothing else is written anywhere; the repo tree may be read-only.
"""
import os

ENTRY = (
    "Day 90: defogged your half of the mirror, warmed your towel at "
    "6:10, took the scratchy one — invoicing you first shower "
    "tomorrow, Dan."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
