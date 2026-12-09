#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun bounty entry.

Writes a single line (1-200 chars) describing Biscuit, a cat whose
criminal record against the houseplants is both specific and complete,
to /output/entry.txt.

Why this line: of three candidates it wins on the judging criteria.
Specificity — it names an exact victim list (three basil plants, two
succulents, one very expensive monstera), not "my cat likes plants".
Real behaviour — napping in the empty pots is something this cat
actually does after the crime. Humour — "tiny green war criminal
with no regrets" lands because the body count earned it.
"""

import os

# One line, 165 chars. A single string literal: no joining, no
# templating, so what the judges read is exactly what is written here.
ENTRY = (
    "Biscuit has murdered three basil plants, two succulents, and one "
    "very expensive monstera, then naps in the empty pots like a tiny "
    "green war criminal with no regrets."
)


def build_entry() -> str:
    """Return the entry line, validated against the bounty rules."""
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Verify what was actually written: one line, 1-200 chars.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt content mismatch"
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
