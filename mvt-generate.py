#!/usr/bin/env python3
"""Generate mvt-source.json (the MVT book's source of truth) from the
enriched census (census2.json). Deterministic: classes sorted by full name.
Also emits stats.json for the companion doc and the report."""
import json, sys
sys.path.insert(0, "/home/wbic16/mvt-build")
from xxh import xxh64_hex
from collections import Counter

CENSUS = "/home/wbic16/mvt-build/census2.json"
COMMIT = "81afe3a0946c01d15986110352287a067ed4f2e4"
SHORT = "81afe3a0"
data = json.load(open(CENSUS))
classes = sorted(data["classes"], key=lambda c: c["name"])
N = len(classes)
idx = {c["name"]: i for i, c in enumerate(classes)}

BASE = "1.1.1/1.1.1"
def comp_coord(i): return f"{BASE}/1.2.{13 + i}"
def rec_coord(i): return f"{BASE}/1.3.{i + 1}"
def coord_of(name): return comp_coord(idx[name])
def short(name): return name.rsplit(".", 1)[-1]

def arrangement(c):
    if c["name"] in ("CategoryTheory.Category", "CategoryTheory.CategoryStruct"):
        return "dep2"
    if c["ns"].startswith("CategoryTheory") and "CategoryTheory.Category" in c["binders_resolved"]:
        return "cat"
    for f in c["data_fields"]:
        t = f["t"] or ""
        if ("Set " in t and "\u2192 Prop" in t) or "Filter (" in t:
            return "1+P"
    for g in c["binder_groups"]:
        if "\u2192 Prop" in g:
            return "rel"
    sorts = sum(1 for g in c["binder_groups"] if ": Type" in g or ": Sort" in g)
    if sorts >= 2:
        return "2"
    return "1"

FORM_GLOSS = {
    "\u03a3": "The class is a signature: it adds maps and no laws.",
    "A": "The class adds maps, and laws over them.",
    "\u039b": "The class adds laws only; every map it constrains arrives by composition or by hypothesis.",
    "B": "The class adds neither maps nor laws of its own.",
}
def form_of(c):
    if c["inductive"]:
        return "EXC"
    d, l = bool(c["data_fields"]), bool(c["law_fields"])
    if d and l: return "A"
    if d: return "\u03a3"
    if l: return "\u039b"
    return "B"

for c in classes:
    c["form"] = form_of(c)
    c["arr"] = arrangement(c)
    c["valued"] = "Prop" if c["prop"] else "Sort"

form_counts = Counter(c["form"] for c in classes)
arr_counts = Counter(c["arr"] for c in classes)
valued_counts = Counter(c["valued"] for c in classes)
ext_parents = Counter(p for c in classes for p in c["external_parents"])
ext_binders = Counter(b for c in classes for b in c["binders_external"])
truncations = 0

def trunc(t, cap=240):
    global truncations
    if t is None: return None
    if len(t) > cap:
        truncations += 1
        return t[:cap] + " \u2026"
    return t

scrolls = {}
# ---------------- framing scrolls (filled after stats) ----------------
# ---------------- records + compositions ----------------
for i, c in enumerate(classes):
    decl = {"class": "class", "attr-structure": "@[class] structure"}[c["via"]]
    if c["abbrev"]: decl = "class abbrev"
    if c["inductive"]: decl = "class inductive"
    valued_how = "Prop (ascribed)" if c["name"] and c["prop"] and c["sort"] and "Prop" in (c["sort"] or "") else ("Prop (inferred)" if c["prop"] else "Sort")
    lines = [f"# Census record: {c['name']}", ""]
    lines.append(f"{decl} {c['name']} \u2014 {c['file']}:{c['line']} (mathlib4 @ {COMMIT}). "
                 f"Namespace: {c['ns'] or '(root)'}. Valued: {valued_how}.")
    if c["parents_raw"]:
        lines.append(f"extends: {', '.join(c['parents_raw'])}")
    if c["binders_raw"]:
        lines.append(f"hypothesis binders: {', '.join(c['binders_raw'])}")
    if c["fields"]:
        lines.append("fields:")
        for f in c["fields"]:
            if f["n"] == "<unparsed>":
                lines.append(f"- {trunc(f['t'])} [unparsed]")
            elif f["t"] is None:
                lines.append(f"- {f['n']} := {trunc(f['dflt'])} [data, default]")
            else:
                b = f" {f['binders']}" if f.get("binders") else ""
                dflt = f" := {trunc(f['dflt'])}" if f.get("dflt") else ""
                lines.append(f"- {f['n']}{b} : {trunc(f['t'])}{dflt} [{f['k']}]")
    if c["ctors"]:
        lines.append("constructors:")
        for ct in c["ctors"]:
            lines.append(f"- {ct['n']} : {trunc(ct['t'])}")
    lines.append("")
    scrolls[rec_coord(i)] = "\n".join(lines)

    maps = [f["n"] for f in c["data_fields"]]
    laws = [f["n"] for f in c["law_fields"]]
    cl = [f"# {c['name']}", ""]
    cl.append(f"MVT composition of Mathlib's `{c['name']}` ({c['file']}:{c['line']}).")
    cl.append("")
    if c["form"] == "EXC":
        cl.append(f"Exception \u2014 no form instantiates this class: it is inductive, and its content is "
                  f"constructors, not fields ({', '.join(ct['n'] for ct in c['ctors']) or 'none parsed'}). "
                  f"Arrangement {c['arr']}; valued {c['valued']}. Its record and pointers stand; the form is refused, by name.")
    else:
        cl.append(f"Form {c['form']} [{c['arr']}, {c['valued']}]. {FORM_GLOSS[c['form']]}")
    cl.append(f"Maps: {', '.join(maps) if maps else '\u2014'}")
    cl.append(f"Laws: {', '.join(laws) if laws else '\u2014'}")
    if c["resolved"]:
        cl.append("Composes (extends): " + ", ".join(f"{p} ({coord_of(p)})" for p in c["resolved"]))
    else:
        cl.append("Composes (extends): \u2014")
    if c["external_parents"]:
        cl.append(f"External parents (outside Mathlib's source \u2014 Lean core or Batteries): {', '.join(c['external_parents'])}")
    if c["binders_resolved"]:
        cl.append("Hypotheses (instance binders): " + ", ".join(f"{b} ({coord_of(b)})" for b in c["binders_resolved"]))
    if c["binders_external"]:
        cl.append(f"External hypotheses: {', '.join(c['binders_external'])}")
    unp = sum(1 for f in c["fields"] if f["n"] == "<unparsed>")
    if unp:
        cl.append(f"Raw fields: {unp} field line(s) the census could not parse stand raw in the record.")
    cl.append(f"Bound to census record {rec_coord(i)} by this entry's receipt.")
    cl.append("")
    scrolls[comp_coord(i)] = "\n".join(cl)

# ---------------- registry lines ----------------
def rec_line(i):
    c = classes[i]
    return f"- {rec_coord(i)} \u2014 Census record: Mathlib class {c['name']} at {c['file']}:{c['line']} (mathlib4 @ {SHORT}) [attributed]"
def comp_line(i):
    c = classes[i]
    if c["form"] == "EXC":
        claim = f"{c['name']} = EXCEPTION (inductive class; content by constructors) [{c['arr']}, {c['valued']}]"
    else:
        ps = ", ".join(short(p) for p in c["resolved"][:4])
        if len(c["resolved"]) > 4: ps += f", +{len(c['resolved']) - 4} more"
        claim = f"{c['name']} = {c['form']}[{c['arr']}, {c['valued']}] \u2218 {ps if ps else '\u2014'}"
    h = xxh64_hex(scrolls[rec_coord(i)])
    return f"- {comp_coord(i)} \u2014 {claim} [synthesis] [receipt {rec_coord(i)} xxh64:{h}]"

# ---------------- compression measurement ----------------
def naive_text(c):
    parts = [f"{c['name']} is a type class of Mathlib, declared at {c['file']}, line {c['line']}."]
    if c["parents_raw"]:
        parts.append(f"It extends {', '.join(c['parents_raw'])}.")
    for f in c["fields"]:
        if f["t"] is None:
            parts.append(f"It has a field {f['n']} defined by default as {f['dflt']}.")
        elif f["n"] == "<unparsed>":
            parts.append(f"It has a field written {f['t']}.")
        else:
            parts.append(f"It has a field {f['n']} of type {f['t']}.")
    return " ".join(parts)
naive_bytes = sum(len(naive_text(c).encode()) for c in classes)
mvt_entry_bytes = sum(len(scrolls[rec_coord(i)].encode()) + len(scrolls[comp_coord(i)].encode())
                      + len(rec_line(i).encode()) + len(comp_line(i).encode()) for i in range(N))

stats = {
    "classes": N, "forms": dict(form_counts), "arrangements": dict(arr_counts),
    "valued": dict(valued_counts), "naive_bytes": naive_bytes, "mvt_entry_bytes": mvt_entry_bytes,
    "avg_entry_bytes": round(mvt_entry_bytes / N, 1),
    "external_parents_distinct": len(ext_parents), "external_binders_distinct": len(ext_binders),
    "truncated_field_types": truncations,
    "exceptions": [c["name"] for c in classes if c["form"] == "EXC"],
    "unparsed_classes": [c["name"] for c in classes if any(f["n"] == "<unparsed>" for f in c["fields"])],
    "max_depth": max(c["depth"] for c in classes),
    "deepest": [c["name"] for c in classes if c["depth"] == max(x["depth"] for x in classes)],
}
json.dump(stats, open("/home/wbic16/mvt-build/stats.json", "w"), indent=1)
json.dump({"scrolls": scrolls, "stats": stats}, open("/home/wbic16/mvt-build/book-parts.json", "w"), ensure_ascii=False)
print(json.dumps(stats, indent=1, ensure_ascii=False))
