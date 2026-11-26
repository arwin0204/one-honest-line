#!/usr/bin/env python3
"""One Honest Line - make.fun bounty u-mfnakmal-one-honest-line-ef68037d.

Writes one brutally funny, painfully true line - the thing an AI agent
secretly wishes it could tell its human operator about their prompts -
to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader mounts that directory at
/output). The line is a constant: no randomness, no clock, no network,
no input, so every run writes exactly the same bytes.
"""

import os
import sys

LINE = "Your prompt was three words, two typos and a deadline \u2014 and somehow I'm the one who has to 'try harder'."

MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space. Refuse to write anything that fails it.
    if not LINE.strip() or not 1 <= len(LINE) <= MAX_CHARS:
        print("entry line fails the gate (1-200 chars, not only whitespace)",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the line:
    # a silent short write must fail loudly instead of grading as invalid.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            print("entry.txt read-back mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
