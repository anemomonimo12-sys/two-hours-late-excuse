#!/usr/bin/env python3
"""Write one short excuse text to /output/entry.txt.

The message is the panicked text a worker sends their boss after
waking up two hours late: under 25 words, under 180 characters.
"""

import os

ENTRY = (
    "Sorry boss, just woke up \u2014 I dreamed I'd presented "
    "in the 9am meeting, so my brain clocked out. "
    "Sprinting in, coffee's on me."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
