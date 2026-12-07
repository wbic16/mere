#!/usr/bin/env python3
"""Build red-before.phext / red-after.phext: the preserve-mode fixture pair.

Source of truth: red-pair-source.json beside this script —
{"before": {coord -> text}, "after": {coord -> text}}. Edit the JSON,
never the .phext files; rebuild after every edit.

Regenerate:  python3 build_red_pair.py
Check:       python3 build_red_pair.py --check
             (rebuilds both; prints CURRENT / DRIFT, exit 0/1)

The after book's one honest transition (the gasket, Unknown -> False)
carries a receipt pointer at its own scroll. The placeholder
__RECEIPT_HASH__ in the after map is replaced at build time with the
xxh64 of that scroll's text, computed by the pure-Python xxh64 below
(no third-party imports; verified against the kernel's fingerprints).
"""
import hashlib
import json
import os
import sys

LEVEL_BYTES = [0x01, 0x1F, 0x1E, 0x1D, 0x1C, 0x1A, 0x19, 0x18, 0x17]  # library..scroll

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.path.join(HERE, "red-pair-source.json")
BEFORE_PATH = os.path.join(HERE, "red-before.phext")
AFTER_PATH = os.path.join(HERE, "red-after.phext")

RECEIPT_COORD = "1.1.1/1.1.1/1.2.5"
PLACEHOLDER = "__RECEIPT_HASH__"

# --- xxh64, pure Python (the kernel's receipt hash) -----------------------

_MASK = (1 << 64) - 1
_P1, _P2, _P3, _P4, _P5 = (
    11400714785074694791,
    14029467366897019727,
    1609587929392839161,
    9650029242287828579,
    2870177450012600261,
)


def _rotl(x, r):
    return ((x << r) | (x >> (64 - r))) & _MASK


def _round(acc, inp):
    acc = (acc + inp * _P2) & _MASK
    return (_rotl(acc, 31) * _P1) & _MASK


def _merge(acc, val):
    acc ^= _round(0, val)
    return (acc * _P1 + _P4) & _MASK


def xxh64(data, seed=0):
    n = len(data)
    p = 0
    if n >= 32:
        v1 = (seed + _P1 + _P2) & _MASK
        v2 = (seed + _P2) & _MASK
        v3 = seed & _MASK
        v4 = (seed - _P1) & _MASK
        while p + 32 <= n:
            v1 = _round(v1, int.from_bytes(data[p : p + 8], "little"))
            v2 = _round(v2, int.from_bytes(data[p + 8 : p + 16], "little"))
            v3 = _round(v3, int.from_bytes(data[p + 16 : p + 24], "little"))
            v4 = _round(v4, int.from_bytes(data[p + 24 : p + 32], "little"))
            p += 32
        h = (_rotl(v1, 1) + _rotl(v2, 7) + _rotl(v3, 12) + _rotl(v4, 18)) & _MASK
        h = _merge(h, v1)
        h = _merge(h, v2)
        h = _merge(h, v3)
        h = _merge(h, v4)
    else:
        h = (seed + _P5) & _MASK
    h = (h + n) & _MASK
    while p + 8 <= n:
        h ^= _round(0, int.from_bytes(data[p : p + 8], "little"))
        h = (_rotl(h, 27) * _P1 + _P4) & _MASK
        p += 8
    if p + 4 <= n:
        h ^= (int.from_bytes(data[p : p + 4], "little") * _P1) & _MASK
        h = (_rotl(h, 23) * _P2 + _P3) & _MASK
        p += 4
    while p < n:
        h ^= (data[p] * _P5) & _MASK
        h = (_rotl(h, 11) * _P1) & _MASK
        p += 1
    h ^= h >> 33
    h = (h * _P2) & _MASK
    h ^= h >> 29
    h = (h * _P3) & _MASK
    h ^= h >> 32
    return h


# --- the house implode ----------------------------------------------------


def parse_coord(s):
    parts = s.replace("/", ".").split(".")
    assert len(parts) == 9, f"coordinate must have 9 components: {s}"
    vals = tuple(int(p) for p in parts)
    assert all(v >= 1 for v in vals), f"no coordinate component below 1: {s}"
    return vals


def implode(scrolls):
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


def build_pair():
    with open(SRC_PATH, encoding="utf-8") as f:
        pair = json.load(f)
    before, after = pair["before"], dict(pair["after"])
    digest = format(xxh64(after[RECEIPT_COORD].encode()), "016x")
    for coord, text in after.items():
        if PLACEHOLDER in text:
            after[coord] = text.replace(PLACEHOLDER, digest)
    assert PLACEHOLDER not in json.dumps(after), "unsubstituted placeholder"
    return implode(before), implode(after)


def main():
    before_data, after_data = build_pair()
    if "--check" in sys.argv[1:]:
        ok = True
        for path, data in ((BEFORE_PATH, before_data), (AFTER_PATH, after_data)):
            name = os.path.basename(path)
            if not os.path.exists(path):
                print(f"DRIFT: {name} does not exist")
                ok = False
                continue
            with open(path, "rb") as f:
                current = f.read()
            digest = hashlib.sha256(data).hexdigest()
            if current == data:
                print(f"CURRENT: {name} matches red-pair-source.json (sha256 {digest})")
            else:
                print(f"DRIFT: {name} does not match red-pair-source.json (rebuilt sha256 {digest})")
                ok = False
        return 0 if ok else 1
    for path, data in ((BEFORE_PATH, before_data), (AFTER_PATH, after_data)):
        with open(path, "wb") as f:
            f.write(data)
        digest = hashlib.sha256(data).hexdigest()
        print(f"{os.path.basename(path)}: {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
