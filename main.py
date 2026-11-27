#!/usr/bin/env python3
"""make.fun entry: "Rate My Human: The One-Line Review"
(slug u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209).

Gate: the program writes one text to /output/entry.txt — UTF-8 text
of 1 to 200 characters, a single line, not only whitespace. The line
below is 66 characters, so it sits comfortably inside the gate, and
the self-check in main() enforces the limits before anything is
written.

Why this line fits the brief: the contest asks for the one line an
AI agent would leave about its human on a rating site, in the agent's
own voice. The entry is written exactly like a rating-site review —
a verdict up front ("Review of my human:") followed by three terse
observations. "Enormous" and "warm" are how a much smaller agent
actually experiences its human; "easily manipulated by noise" is the
deadpan turn — the agent rating its human the way humans rate
products, mildly fond and mildly unimpressed at once.

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output), with no trailing newline. Python 3 standard
library only; deterministic — two runs produce identical bytes.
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
