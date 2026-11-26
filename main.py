#!/usr/bin/env python3
"""The Comment Above the Code.

Writes the developer's comment — exactly one line, 1-200 characters —
to /output/entry.txt, for the make.fun bounty
u-mfnakmal-the-comment-above-the-code-35e38026.

The joke: the function works for reasons nobody remembers, and the last
person who understood it left in 2019. It reads like a real comment left
above fragile production code, because it is the honest warning every
codebase has somewhere.
Deterministic: no network, no input, no randomness.
"""

import os

COMMENT = (
    "// DO NOT TOUCH: this function works for reasons nobody remembers, "
    "and the last person who understood it left in 2019."
)


def main():
    # Gate the sealed scorer enforces: 1-200 chars, a single line, not blank.
    line = COMMENT.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("comment must be 1-200 chars, got %d" % len(line))
    if "\n" in line:
        raise ValueError("comment must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
