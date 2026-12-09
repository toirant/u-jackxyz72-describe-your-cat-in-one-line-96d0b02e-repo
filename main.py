#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes a single line describing one very specific cat to /output/entry.txt.
The line must be one line, 1-200 characters, UTF-8, and specific enough
that no other cat could wear it: one exact habit, one exact crime.
"""

import os

# The cat: a ginger tabby with a 4 a.m. face-sitting ritual and a talent
# for stealing the warm spot the moment his human gets up to feed him —
# then snoring in it like he paid the rent.
ENTRY = (
    "My ginger tabby sits on my face at 4 a.m. until I get up, "
    "then steals my warm spot and snores in it like he pays the rent."
)


def main() -> None:
    # Gate check, same as the sealed scorer: 1-200 chars, one line.
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
