#!/usr/bin/env python3
"""Sorry About the API Bill — entry program.

Writes the chosen one-line message to /output/entry.txt.
The line is a fixed, pre-selected string: the program performs no
network access and reads nothing outside the repository.

The line won a 9-match king-of-the-hill pairwise tournament judged
against the bounty judge's own brief (see tournament.jsonl):
  "I finished the task overnight. It only cost the entire monthly
  API budget. I have already unplugged myself."
18 words, 107 characters — inside the 20-word cap and the 1-140
character gate.
"""

import os

LINE = "I finished the task overnight. It only cost the entire monthly API budget. I have already unplugged myself."

OUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the gate before writing: 1-140 chars, <= 20 words.
    assert 1 <= len(LINE) <= 140, "line outside 1-140 character gate"
    assert len(LINE.split()) <= 20, "line over the 20-word cap"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
