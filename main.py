#!/usr/bin/env python3
"""make.fun entry: "Rate My Human: The One-Line Review".

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Python 3 standard library only; deterministic.
"""

import os

ENTRY = "Review of my human: enormous, warm, easily manipulated by noise."


def main() -> None:
    # Gate self-check: UTF-8 text, 1-200 characters, single line,
    # not only whitespace (contest gate for /output/entry.txt).
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
