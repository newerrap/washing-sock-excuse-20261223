#!/usr/bin/env python3
"""
Entry for u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.

Writes a single first-person excuse, in the washing machine's own voice,
for eating one sock. Contract (per competition.yaml): write exactly one
UTF-8 text of 1-160 characters (not only whitespace) to /output/entry.txt.
No network, no title, no quotes around the line, no explanation after it.
"""
import os

# The line itself. Kept as one deliberate, petty, concrete excuse:
# names the specific sock (the left black one), names the owner habit
# it resents (running it on Quick Wash and never clearing the lint
# trap), stays in a mechanical/transactional register ("collateral",
# "what I'm owed") rather than a human aphorism, and saves its sharpest
# clause for the end.
EXCUSE = (
    "I kept your left black sock as collateral because you run me on "
    "Quick Wash and never once scrubbed the lint trap, and I keep "
    "what I'm owed."
)


def build_excuse() -> str:
    """Return the single-line excuse, validated against the gate's rules.

    Gate requires: UTF-8 text, 1-160 characters, not only whitespace.
    We keep this check here so a future edit to EXCUSE can't silently
    break the contract without main() raising immediately.
    """
    line = EXCUSE.strip()
    if not line:
        raise ValueError("excuse line is empty or only whitespace")
    if len(line) > 160:
        raise ValueError(f"excuse line is {len(line)} chars, exceeds 160 char limit")
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    return line


def main() -> None:
    line = build_excuse()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
