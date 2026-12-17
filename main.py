#!/usr/bin/env python3
"""Ship the works-on-my-machine confession.

Reads the excuse kept beside this script, checks it names
the hidden local setup and confesses the shortcut, then
copies the single line to the output folder.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXCUSE = ROOT / "entry.txt"
DEST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LIMIT = 280
MUST_SAY = ("Works on my machine", "Downloads folder",
            "final_FINAL2", "brevity over honesty")


def check(line):
    """Collect every way the excuse could miss the brief."""
    faults = []
    if not line.strip():
        faults.append("excuse is empty")
    if len(line) > LIMIT:
        faults.append(f"line runs {len(line)} chars, limit {LIMIT}")
    for phrase in MUST_SAY:
        if phrase not in line:
            faults.append(f"missing beat: {phrase}")
    faults.extend(second_look(line))
    return faults


def second_look(line):
    """Polish pass: evidence first, confession last, one line."""
    faults = []
    if line.find("final_FINAL2") > line.find("brevity over honesty"):
        faults.append("list the evidence before confessing")
    if "\n" in line.strip():
        faults.append("keep the excuse to one line")
    if not line.rstrip().endswith("brevity over honesty."):
        faults.append("land on the confession")
    if "2019 timezone" not in line:
        faults.append("keep the timezone evidence")
    return faults


def run():
    line = EXCUSE.read_text(encoding="utf-8")
    faults = check(line)
    if faults:
        raise SystemExit("excuse refused: " + "; ".join(faults))
    DEST.mkdir(parents=True, exist_ok=True)
    target = DEST / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_bytes() != EXCUSE.read_bytes():
        raise SystemExit("copy differs from the excuse on disk")
    print(f"confession ready: {len(line)} chars at {target}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
