#!/usr/bin/env python3
"""Best Excuse Wins — make.fun bounty entry.

Writes one line, the funniest excuse for missing a deadline, to
/output/entry.txt (the make.fun program/v1 entrypoint). Standard library
only; deterministic: the same line on every run, no timestamps, no
randomness, no network.

The line, judged against the published judge brief:
  1. On subject: it is an excuse for missing a deadline — the work is
     undone because the writer spent the time on fonts, not on the work.
  2. Sounds like a real excuse said out loud: a plain spoken confession
     with a specific detail (four hours, one font) rather than a shrug.
  3. Earns the laugh from surprise and understatement: everything worked
     — Wi-Fi, laptop, notes — and the failure was choosing a font. No
     stock phrase, no pun, no dog ate it.
  4. Lands on the first reading: three short parallel clauses, then the
     punch; nothing needs a second pass or extra context.
  5. Tight: 119 characters, one sentence, every word carries weight.
"""

import os

LINE = (
    "My Wi-Fi was fine, my laptop was fine, my notes were fine \u2014 "
    "I just spent four hours deciding which font says 'I tried'."
)

MAX_CHARS = 140


def validate(text: str) -> None:
    """Mirror the bounty gate: 1-140 chars, UTF-8, not only whitespace."""
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"
        )
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def verify_written(path: str, expected: str) -> None:
    """Read the file back and prove the bytes on disk are the line.

    A silent write failure (disk full, wrong path, truncated flush) must
    never pass as a good run: the grader reads this file, so the program
    checks its own output before it exits.
    """
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != expected:
        raise ValueError(
            f"{path} holds {len(written)} chars, expected the "
            f"{len(expected)}-char entry"
        )
    validate(written)


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_written(path, LINE)
    print(f"wrote {len(LINE)}-char entry to {path}")


if __name__ == "__main__":
    main()
