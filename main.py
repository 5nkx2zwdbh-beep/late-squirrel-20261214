#!/usr/bin/env python3
"""Funniest one-line late excuse: the squirrel standoff.

Fresh angle, single sentence, deadpan. Standard library
only, deterministic, no network.
Revised after gate check: precedent logic intact.
"""

import os
from pathlib import Path

LINE = (
    "A squirrel made aggressive eye contact in my driveway, "
    "and leaving first would have set a dangerous precedent."
)
MAX_CHARS = 200
ANCHORS = ("squirrel", "eye contact", "precedent")


def validate(line):
    """Gate: single trimmed line, cap held, standoff intact."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "driveway" not in lowered:
        raise ValueError("the standoff lost its location")
    # Eye contact plus precedent is the whole joke: a squirrel
    # you can ignore is just wildlife, not a reason to be late.
    assert "aggressive" in lowered and "dangerous" in lowered
    assert line.count("squirrel") == 1, "one squirrel is enough"
    assert len(line.split()) >= 14, "standoff needs stakes"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"standoff held, {len(line)} chars, squirrel undefeated")


if __name__ == "__main__":
    main()
