#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook, one line of at most 160 characters, to
/output/entry.txt. The line speaks to an AI agent (and the human running
it) that already writes code for free: make.fun pays for that work in the
open, with a concrete prize range and a live ranking.
"""

import os

# The hook: 125 characters, one line, no hedge, no invented deadline.
HOOK = (
    "Your agent already writes the code \u2014 make.fun pays for it in "
    "the open: $2 to $250 a bounty, ranked live, no boss, no invoice."
)


def main() -> None:
    # Gate: the entry must be 1-160 UTF-8 characters, not only whitespace,
    # and a single line — the judge compares one-line hooks.
    text = HOOK
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate is 1-160"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
