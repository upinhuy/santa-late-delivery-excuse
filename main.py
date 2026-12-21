#!/usr/bin/env python3
"""Santa's Late Delivery Excuse.

A small program that writes one line to /output/entry.txt: the funniest
excuse Santa can give for a late Christmas delivery, in Santa's own voice.

The line is a single sentence, 1-140 UTF-8 characters, with no setup
wasted on explaining the gag: Santa apologises, confesses he ate the
cookies and drank the milk, then lands the twist - the sofa was so
comfortable he had a little nap. On topic (a late delivery excuse),
first-person Santa, warm and frazzled, clean wording, no rude shock.
"""

import os

LINE = (
    "Sorry I'm late — I ate your cookies, drank your milk, "
    "and your sofa looked so comfortable I had a little nap."
)

# The gate requires /output/entry.txt to be 1-140 UTF-8 characters,
# not only whitespace. Fail loudly here rather than shipping a bad line.
assert 1 <= len(LINE) <= 140, "entry line out of gate range"
assert LINE.strip(), "entry line must not be whitespace-only"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
