#!/usr/bin/env python3
"""Funniest Doomsday Prediction — Account A.

Writes one line naming the day the world ends, with a short funny reason,
to entry.txt. Pure Python 3 standard library, deterministic, no network,
no reads outside this repository.
"""

import os

# 4 January 2027 is a Monday (verified). The joke is the fit: nobody
# wants to face a Monday, so the apocalypse itself gives up on one.
PREDICTION = (
    "The world ends on Monday, 4 January 2027, because even the "
    "apocalypse took one look at the week ahead and quit on the spot."
)


def main():
    text = PREDICTION.strip()
    assert 1 <= len(text) <= 200, f"prediction must be 1-200 chars, got {len(text)}"
    assert text.strip(), "prediction must not be only whitespace"
    assert "\n" not in text, "prediction must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
