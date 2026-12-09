#!/usr/bin/env python3
"""Analyze census.json (v4): resolve parents/binders, classify fields
(data vs law) in two phases around a valuedness fixpoint, compute shape
statistics and composition depth. Writes the enriched census."""
import json, re, sys
from collections import Counter

data = json.load(open(sys.argv[1]))
classes = data["classes"]
index = {}
for c in classes: index[c["name"]] = c
print(f"total classes: {len(classes)}; distinct full names: {len(index)}")
explicit_prop = {c["name"] for c in classes if c["prop"]}
print(f"explicitly Prop-valued (sort ascription): {len(explicit_prop)}")

def frames_of(c): return c["ns"].split(".") if c["ns"] else []
def resolve(raw, frames):
    for i in range(len(frames), -1, -1):
        cand = ".".join(frames[:i] + [raw]) if i > 0 else raw
        if cand in index: return cand
    return None

REL = ["\u2194", "\u2260", "\u2264", "\u2208", "\u2286", "\u2282", "\u228a", "\u2223", "<", "="]
PROP_HEADS = {"Nonempty","IsEmpty","Subsingleton","Unique","WellFounded","Acc","Eq","HEq",
              "Iff","And","Or","Not","True","False","Exists",
              "Function.Surjective","Function.Injective","Function.Bijective",
              "Measurable","Cauchy","Tendsto","Continuous","IsCompact","IsClosed",
              "Dense","DenseRange","IsConnected","IsUnit",
              "IsIntegral","CMDiff","ContMDiff","UniformContinuous","IsBlock",
              "IsTrivialBlock","Hereditary","JointEmbedding","Amalgamation","Joined",
              "GaloisConnection"}

def depth0_positions(s, targets):
    d = 0; hits = []
    for i, ch in enumerate(s):
        if ch in "([{": d += 1
        elif ch in ")]}": d -= 1
        elif d == 0 and ch in targets: hits.append(i)
    return hits

def codomain(t):
    t = " ".join(t.split())
    if " := " in t: t = t.split(" := ")[0]
    while t.startswith("\u2200"):
        commas = depth0_positions(t, ",")
        if not commas: break
        t = t[commas[0]+1:].strip()
    arrows = depth0_positions(t, "\u2192")
    return t[arrows[-1]+1:].strip() if arrows else t

def head_of(cod):
    mm = re.match(r"(\u00ab[^\u00bb]*\u00bb|[A-Za-z_][\w.']*)", cod)
    return mm.group(1).rstrip(".") if mm else None

def classify(t, frames, prop_set):
    if t is None: return "data"
    t = " ".join(t.split())
    if t == "Prop": return "data"
    cod = codomain(t)
    if cod == "Prop": return "data"
    if cod.startswith("\u2203"): return "prop"
    if depth0_positions(cod, "".join(REL)): return "prop"
    head = head_of(cod)
    if head:
        if head in PROP_HEADS: return "prop"
        r = resolve(head, frames)
        if r and r in prop_set: return "prop"
    return "data"

def classify_all(prop_set):
    for c in classes:
        frames = frames_of(c)
        for f in c["fields"]:
            f["k"] = classify(f["t"], frames, prop_set)
        sib_preds = {g["n"] for g in c["fields"] if g["t"] and g["k"] == "data"
                     and g["t"].rstrip().endswith("Prop")}
        for f in c["fields"]:
            if f["t"] and f["k"] == "data" and head_of(codomain(f["t"])) in sib_preds:
                f["k"] = "prop"
        c["data_fields"] = [f for f in c["fields"] if f["k"] == "data"]
        c["law_fields"] = [f for f in c["fields"] if f["k"] == "prop"]

for c in classes:
    frames = frames_of(c)
    c["resolved"] = []
    c["external_parents"] = []
    for raw in c["parents_raw"]:
        r = resolve(raw, frames)
        (c["resolved"] if r else c["external_parents"]).append(r or raw)
    c["binders_resolved"] = []
    c["binders_external"] = []
    for raw in c["binders_raw"]:
        r = resolve(raw, frames)
        (c["binders_resolved"] if r else c["binders_external"]).append(r or raw)

classify_all(explicit_prop)

# valuedness fixpoint: a class is data-carrying if it has a data field, an
# external parent (assumed carrying), or a data-carrying resolved parent.
# It is Prop-valued if explicitly ascribed, or if it carries no data and
# has content (law fields, constructors, or parents).
carrying = {}
def is_carrying(name, seen=None):
    if name in carrying: return carrying[name]
    c = index[name]
    v = bool(c["data_fields"]) or bool(c["external_parents"]) or \
        any(is_carrying(p, seen) for p in c["resolved"])
    carrying[name] = v
    return v
for c in classes: is_carrying(c["name"])
prop_final = set()
for c in classes:
    has_content = bool(c["fields"]) or bool(c["ctors"]) or bool(c["resolved"]) or bool(c["external_parents"])
    c["prop"] = (c["name"] in explicit_prop) or (not carrying[c["name"]] and has_content)
    if c["prop"]: prop_final.add(c["name"])
print(f"Prop-valued after inference: {len(prop_final)}")

classify_all(prop_final)  # second pass with the full Prop set

shapes = Counter()
for c in classes:
    shapes[(bool(c["data_fields"]), bool(c["law_fields"]), c["prop"])] += 1
print("\nshape (has_data, has_law, prop_valued) -> count:")
for k in sorted(shapes): print("  ", k, shapes[k])
print("\nparents histogram:", Counter(len(c['parents_raw']) for c in classes).most_common())
print("parentless classes:", sum(1 for c in classes if not c['parents_raw']))
print("classes whose parents are all external:", sum(1 for c in classes if c['parents_raw'] and not c['resolved']))
print("unparsed fields:", sum(1 for c in classes for f in c['fields'] if f['n'] == '<unparsed>'))
print("classes with unparsed fields:", sum(1 for c in classes if any(f['n'] == '<unparsed>' for f in c['fields'])))
print("\ntop resolved parents:", Counter(p for c in classes for p in c['resolved']).most_common(10))
print("top external parents:", Counter(p for c in classes for p in c['external_parents']).most_common(12))
print("top binder references:", Counter(b for c in classes for b in c['binders_resolved']).most_common(10))

sys.setrecursionlimit(100000)
memo = {}
def depth(name, seen=frozenset()):
    if name in memo: return memo[name]
    if name in seen: return 0
    ps = index[name]["resolved"]
    d = 0 if not ps else 1 + max(depth(p, seen | {name}) for p in ps)
    memo[name] = d
    return d
depths = {c["name"]: depth(c["name"]) for c in classes}
for c in classes: c["depth"] = depths[c["name"]]
print("\ndeepest chains:", sorted(depths.items(), key=lambda kv: -kv[1])[:6])
print("depth histogram:", sorted(Counter(depths.values()).items()))
json.dump(data, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print("\nwrote", sys.argv[2])
