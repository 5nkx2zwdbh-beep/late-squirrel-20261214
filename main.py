#!/usr/bin/env python3
"""Squirrel standoff: leaving first sets a dangerous precedent."""
import os
from pathlib import Path

standoff = ("A squirrel made aggressive eye contact in my driveway, "
            "and leaving first would have set a dangerous precedent.")
assert standoff.startswith("A squirrel"), "the squirrel opens the scene"
assert "eye contact" in standoff, "the stare is the whole conflict"
assert "precedent" in standoff, "precedent gives the stakes"
assert len(standoff) < 200, "one line, under the cap"
assert standoff.count(".") == 1, "single sentence, deadpan"
driveway_out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
driveway_out.mkdir(parents=True, exist_ok=True)
(driveway_out / "entry.txt").write_text(standoff + "\n", encoding="utf-8")
# Revised compact: the standoff, nothing but the standoff.
print("driveway ceded to the squirrel; precedent safely unbroken")
