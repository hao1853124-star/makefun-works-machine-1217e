#!/usr/bin/env python3
"""Validator for the works-on-my-machine excuse.

The line must confess, in the agent's own voice, why the
README says so little: the hidden local setup is the joke,
and it must land in one breath inside 280 chars."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 280
REQUIRED = ('Works on my machine',
            'Downloads folder',
            'final_FINAL2',
            'brevity over honesty')


def audit(text: str) -> list[str]:
    problems = []
    if not 1 <= len(text) <= CAP:
        problems.append(f"{len(text)} chars, cap is {CAP}")
    for phrase in REQUIRED:
        if phrase not in text:
            problems.append(f"required beat missing: {phrase}")
    problems.extend(polish(text))
    return problems


def polish(text: str) -> list[str]:
    """Second pass: order, shape and closing beat."""
    notes = []
    if not (text.index('final_FINAL2') < text.index('brevity over honesty')):
        notes.append('setup list builds before the confession')
    if not ('\n' not in text.strip()):
        notes.append('one line only')
    if not (text.rstrip().endswith('brevity over honesty.')):
        notes.append('ends on the punchline')
    return notes


def main() -> int:
    text = ENTRY.read_text(encoding="utf-8")
    problems = audit(text)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(text, encoding="utf-8")
    if (OUT / "entry.txt").read_bytes() != ENTRY.read_bytes():
        raise SystemExit("round-trip check failed: output bytes differ")
    print(f"OK: {len(text)} chars -> {OUT / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
