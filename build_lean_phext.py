#!/usr/bin/env python3
"""Build lean.phext: the leanmath.ai course — "Learn Lean through code
and mathematics" — distilled into Mere claims, with its charter,
census, and route map in Book 1.

This book is DESCRIPTION, not evidence: Lean is exiled as evidence in
this house, and nothing in the book gives a mathematical claim any
standing. The course's statements stand [attributed] to leanmath.ai;
only what we checked ourselves (the census, the route map's edges as
published) stands [verified].

Source of truth: lean-source.json beside this script — a flat map
of 9D coordinate -> scroll text. Edit the JSON (via its generator),
never the .phext; rebuild after every edit.

Regenerate:  python3 build_lean_phext.py
Check:       python3 build_lean_phext.py --check
             (rebuilds to a temp file; prints CURRENT / DRIFT, exit 0/1)

Conventions follow the house builders (build_tasks_phext.py): the 9
phext delimiters, coordinates 1-indexed, implode walks sorted
coordinates. Output is deterministic for a given source file.

Copyright (c) 2026 Phext, Inc.
"""
import hashlib
import json
import os
import sys
import tempfile

LEVEL_BYTES = [0x01, 0x1F, 0x1E, 0x1D, 0x1C, 0x1A, 0x19, 0x18, 0x17]  # library..scroll

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.path.join(HERE, "lean-source.json")
OUT_PATH = os.path.join(HERE, "lean.phext")


def parse_coord(s):
    parts = s.replace("/", ".").split(".")
    assert len(parts) == 9, f"coordinate must have 9 components: {s}"
    vals = tuple(int(p) for p in parts)
    assert all(v >= 1 for v in vals), f"no coordinate component below 1: {s}"
    return vals


def implode(scrolls):
    """scrolls: dict coord-string -> text. Same state machine as
    build_tasks_phext.py."""
    items = sorted(((parse_coord(k), v) for k, v in scrolls.items()))
    out = bytearray()
    state = [1] * 9
    for target, text in items:
        for lvl in range(9):
            while state[lvl] < target[lvl]:
                out.append(LEVEL_BYTES[lvl])
                state[lvl] += 1
                for j in range(lvl + 1, 9):
                    state[j] = 1
        assert tuple(state) == target, (state, target)
        out += text.encode()
    return bytes(out)


def build_bytes():
    with open(SRC_PATH, encoding="utf-8") as f:
        scrolls = json.load(f)
    return implode(scrolls)


def main():
    data = build_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if "--check" in sys.argv[1:]:
        if not os.path.exists(OUT_PATH):
            print("DRIFT: lean.phext does not exist")
            return 1
        with open(OUT_PATH, "rb") as f:
            current = f.read()
        if current == data:
            print(f"CURRENT: lean.phext matches lean-source.json (sha256 {digest})")
            return 0
        print(f"DRIFT: lean.phext does not match lean-source.json (rebuilt sha256 {digest})")
        return 1
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    print(f"lean.phext: {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
