#!/usr/bin/env python3
"""Last Slice, One Line — make.fun bounty u-adzinsyariif-last-slice-one-line-12be72c5.

Writes a single line, in the voice of the last slice of pizza nobody took,
to /output/entry.txt, then self-checks the sealed gate:
UTF-8, 1-140 characters, not only whitespace, exactly one line.
"""

import os
import sys

# The line. One comic engine: on hold with the box; the fridge light is the
# only one who still picks up. First person, punch at the end.
LINE = "I've been on hold with this box since Tuesday — and the fridge light is the only one who still picks up."


def main() -> int:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    # Self-check: read back exactly what was written and gate it.
    with open(out_path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    print(f"OK: {len(text)} chars -> {out_path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
