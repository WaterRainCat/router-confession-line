#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes exactly one line — the router's confession — to /output/entry.txt
(or $OUTPUT_PATH when set, for local testing).
"""

import os
import sys

# First candidate, written before the shortlist in IDEA.md was judged:
# "I time my death for your ranked match because you unplugged me during
#  my firmware update in March and we never discussed it."
# It has a real grudge, but it is about gaming, not the movie nights the
# brief asks for, and it takes a beat too long to land. The final line
# below won the comparison in IDEA.md: a precise death time, a counted
# movie-night grudge, and a deadpan role reversal, in one short sentence.
LINE = (
    "I die at 11:47 on purpose: that's your third 'one more episode,' "
    "and someone has to enforce bedtime."
)


def main() -> int:
    line = LINE.strip()

    # Self-check against the gate: non-empty, a single line, at most 280
    # characters, encodable as UTF-8.
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} characters, over the 280 limit")
    line.encode("utf-8")  # raises if not encodable

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    print(f"wrote {len(line)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
