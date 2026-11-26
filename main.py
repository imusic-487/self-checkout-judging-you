#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — make.fun bounty entry.

Writes a single funny line (at most 200 characters) to /output/entry.txt:
one remark in the voice of a smug, judgmental self-checkout machine,
aimed at a shopper buying twelve yoghurts and nothing else.

The line is a fixed string. No network, no randomness, no files outside
this repository are read: the program is fully deterministic so the
graded run produces exactly the text tested here.
"""

from pathlib import Path

ENTRY = (
    "Twelve yoghurts, no spoon, no plan. I've seen healthier "
    "decisions from the expired milk."
)


def main() -> None:
    # Fail loudly instead of shipping an entry the gate would refuse.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character, 1 to 200.
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
