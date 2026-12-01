#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes one funny line, in a cat's voice, complaining about its human,
to /output/entry.txt (or $ENTRY_OUTPUT when set).

No arguments. Deterministic: the same line every run. Exit 0.
"""

import os
import sys

COMPLAINT = (
    "You refilled your coffee twice this morning and stepped right over me "
    "to do it, while my bowl sat empty. I have noted this betrayal."
)


def main() -> int:
    if not 100 <= len(COMPLAINT) <= 140:
        print(
            f"complaint is {len(COMPLAINT)} chars, expected 100-140",
            file=sys.stderr,
        )
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(COMPLAINT + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
