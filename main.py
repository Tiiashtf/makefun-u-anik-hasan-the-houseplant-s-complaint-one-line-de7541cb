#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water to /output/entry.txt.

The line (17 words, 96 characters, one line):
  I filed a formal complaint with the sun. It reviewed the evidence
  and ruled: you're the problem.

Why this line: it is a dry, deadpan accusation, not a cute plea and
not a pun. The plant escalates its neglect to the sun -- the one
authority in its world that actually shows up every day -- and the
sun rules against the owner. Fresh angle, no photosynthesis /
drama-queen / "water me" recycling; the plant's character (leaves,
light, thirst, a week of being ignored) shapes the complaint, and
the strongest word, "problem", lands last.
"""

import os

LINE = (
    "I filed a formal complaint with the sun. "
    "It reviewed the evidence and ruled: you're the problem."
)


def main() -> None:
    # The harness writes to /output; honour an explicit override so the
    # program also runs unchanged in sandboxes that place output elsewhere.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
